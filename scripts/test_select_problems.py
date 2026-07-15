"""Unit tests for select_problems — the spaced-repetition math is the core.

Run: python -m unittest discover -s scripts -p 'test_*.py'
"""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from datetime import date
from pathlib import Path

from select_problems import (
    INTERVALS_DAYS,
    MAX_INTERVAL_INDEX,
    advance_on_pass,
    chapter_folder,
    compute_next_review,
    format_due_entry,
    load_state,
    main as cli_main,
    new_mistake_entry,
    reset_on_fail,
    save_state,
    select_due,
)


class TestIntervals(unittest.TestCase):
    def test_intervals_match_spec(self):
        self.assertEqual(INTERVALS_DAYS, [1, 3, 7, 14])
        self.assertEqual(MAX_INTERVAL_INDEX, 3)

    def test_compute_next_review_index_0(self):
        self.assertEqual(
            compute_next_review(0, date(2026, 7, 12)),
            date(2026, 7, 13),
        )

    def test_compute_next_review_index_1(self):
        self.assertEqual(
            compute_next_review(1, date(2026, 7, 12)),
            date(2026, 7, 15),
        )

    def test_compute_next_review_index_2(self):
        self.assertEqual(
            compute_next_review(2, date(2026, 7, 12)),
            date(2026, 7, 19),
        )

    def test_compute_next_review_index_3(self):
        self.assertEqual(
            compute_next_review(3, date(2026, 7, 12)),
            date(2026, 7, 26),
        )

    def test_out_of_range_raises(self):
        with self.assertRaises(ValueError):
            compute_next_review(-1, date(2026, 7, 12))
        with self.assertRaises(ValueError):
            compute_next_review(4, date(2026, 7, 12))


class TestAdvanceOnPass(unittest.TestCase):
    def test_advance_from_0_to_1(self):
        entry = _sample_entry(interval_index=0, next_review=date(2026, 7, 13))
        result = advance_on_pass(entry, date(2026, 7, 13))
        self.assertIsNotNone(result)
        self.assertEqual(result["interval_index"], 1)
        self.assertEqual(result["next_review"], date(2026, 7, 16))
        self.assertEqual(result["last_attempt"], date(2026, 7, 13))

    def test_advance_from_1_to_2(self):
        entry = _sample_entry(interval_index=1, next_review=date(2026, 7, 16))
        result = advance_on_pass(entry, date(2026, 7, 16))
        self.assertEqual(result["interval_index"], 2)
        self.assertEqual(result["next_review"], date(2026, 7, 23))

    def test_advance_from_2_to_3(self):
        entry = _sample_entry(interval_index=2, next_review=date(2026, 7, 23))
        result = advance_on_pass(entry, date(2026, 7, 23))
        self.assertEqual(result["interval_index"], 3)
        self.assertEqual(result["next_review"], date(2026, 8, 6))

    def test_advance_from_3_graduates(self):
        entry = _sample_entry(interval_index=3, next_review=date(2026, 7, 26))
        result = advance_on_pass(entry, date(2026, 7, 26))
        self.assertIsNone(result)

    def test_full_progression_from_new_entry(self):
        entry = new_mistake_entry(
            "thomas15e-5.3-17",
            "Thomas Calculus 15e, 5.3 #17",
            "5",
            "definite-integral",
            date(2026, 1, 1),
        )
        # Fresh mistake on 1/1: next_review = 1/2 (index 0).
        self.assertEqual(entry["next_review"], date(2026, 1, 2))
        # Pass on 1/2 -> index 1, next 1/5.
        r = advance_on_pass(entry, date(2026, 1, 2))
        self.assertEqual(r["interval_index"], 1)
        self.assertEqual(r["next_review"], date(2026, 1, 5))
        # Pass on 1/5 -> index 2, next 1/12.
        r = advance_on_pass(entry, date(2026, 1, 5))
        self.assertEqual(r["interval_index"], 2)
        self.assertEqual(r["next_review"], date(2026, 1, 12))
        # Pass on 1/12 -> index 3, next 1/26.
        r = advance_on_pass(entry, date(2026, 1, 12))
        self.assertEqual(r["interval_index"], 3)
        self.assertEqual(r["next_review"], date(2026, 1, 26))
        # Pass on 1/26 -> graduated.
        self.assertIsNone(advance_on_pass(entry, date(2026, 1, 26)))


class TestResetOnFail(unittest.TestCase):
    def test_reset_from_index_2(self):
        entry = _sample_entry(
            interval_index=2,
            next_review=date(2026, 7, 19),
            wrong_count=1,
        )
        result = reset_on_fail(entry, date(2026, 7, 15))
        self.assertEqual(result["interval_index"], 0)
        self.assertEqual(result["wrong_count"], 2)
        self.assertEqual(result["next_review"], date(2026, 7, 16))
        self.assertEqual(result["last_attempt"], date(2026, 7, 15))

    def test_reset_from_index_3(self):
        entry = _sample_entry(interval_index=3, wrong_count=1)
        result = reset_on_fail(entry, date(2026, 7, 15))
        self.assertEqual(result["interval_index"], 0)
        self.assertEqual(result["wrong_count"], 2)


class TestSelectDue(unittest.TestCase):
    def _entries(self):
        return [
            {"id": "a", "next_review": date(2026, 7, 10)},
            {"id": "b", "next_review": date(2026, 7, 12)},
            {"id": "c", "next_review": date(2026, 7, 13)},
            {"id": "d", "next_review": date(2026, 7, 14)},
        ]

    def test_selects_today_and_earlier(self):
        due = select_due(self._entries(), date(2026, 7, 13))
        self.assertEqual([e["id"] for e in due], ["a", "b", "c"])

    def test_excludes_all_when_none_due(self):
        due = select_due(self._entries(), date(2026, 7, 9))
        self.assertEqual(due, [])

    def test_accepts_iso_string_next_review(self):
        entries = [{"id": "a", "next_review": "2026-07-10"}]
        due = select_due(entries, date(2026, 7, 13))
        self.assertEqual([e["id"] for e in due], ["a"])

    def test_empty_input(self):
        self.assertEqual(select_due([], date(2026, 7, 13)), [])


class TestNewMistakeEntry(unittest.TestCase):
    def test_defaults(self):
        entry = new_mistake_entry(
            "thomas15e-5.3-17",
            "Thomas Calculus 15e, 5.3 #17",
            "5",
            "definite-integral",
            date(2026, 7, 12),
        )
        self.assertEqual(entry["wrong_count"], 1)
        self.assertEqual(entry["interval_index"], 0)
        self.assertEqual(entry["last_attempt"], date(2026, 7, 12))
        self.assertEqual(entry["next_review"], date(2026, 7, 13))
        self.assertEqual(entry["chapter"], "5")

    def test_chapter_coerced_to_str(self):
        entry = new_mistake_entry("x", "src", 8, "t", date(2026, 1, 1))
        self.assertEqual(entry["chapter"], "8")


class TestChapterFolder(unittest.TestCase):
    def test_pads_to_two_digits(self):
        self.assertEqual(chapter_folder("5"), "ch05")
        self.assertEqual(chapter_folder(5), "ch05")
        self.assertEqual(chapter_folder("12"), "ch12")


class TestFormatDueEntry(unittest.TestCase):
    def test_includes_mistake_log_path(self):
        entry = {
            "id": "thomas15e-5.3-17",
            "source": "Thomas Calculus 15e, 5.3 #17",
            "chapter": "5",
            "topic": "definite-integral",
            "wrong_count": 2,
            "last_attempt": date(2026, 7, 12),
            "interval_index": 1,
        }
        out = format_due_entry(entry)
        self.assertIn("Thomas Calculus 15e, 5.3 #17", out)
        self.assertIn("mistakes/ch05/thomas15e-5.3-17.md", out)
        self.assertIn("topic: definite-integral", out)
        self.assertIn("wrong_count: 2", out)
        self.assertIn("interval: 3d", out)


class TestPersistence(unittest.TestCase):
    def test_roundtrip_preserves_entries(self):
        entries = [
            new_mistake_entry(
                "thomas15e-5.3-17",
                "Thomas Calculus 15e, 5.3 #17",
                "5",
                "definite-integral",
                date(2026, 7, 12),
            ),
            new_mistake_entry(
                "thomas15e-8.1-3",
                "Thomas Calculus 15e, 8.1 #3",
                "8",
                "integration-by-parts",
                date(2026, 7, 11),
            ),
        ]
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            save_state(path, entries)
            loaded = load_state(path)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["id"], "thomas15e-5.3-17")
            self.assertEqual(loaded[0]["next_review"], date(2026, 7, 13))
            self.assertEqual(loaded[1]["chapter"], "8")

    def test_load_missing_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(load_state(Path(td) / "nope.yaml"), [])

    def test_load_comment_only_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            path.write_text("# only a comment\n", encoding="utf-8")
            self.assertEqual(load_state(path), [])

    def test_save_empty_writes_header_only(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            save_state(path, [])
            text = path.read_text(encoding="utf-8")
            self.assertIn("Auto-managed", text)
            self.assertEqual(load_state(path), [])


class TestCLI(unittest.TestCase):
    def _run(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli_main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_list_empty(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            code, out, _ = self._run(
                ["list", "--state", str(path), "--as-of", "2026-07-13"]
            )
            self.assertEqual(code, 0)
            self.assertIn("No reviews due", out)

    def test_default_subcommand_is_list(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            code, out, _ = self._run(
                ["--state", str(path), "--as-of", "2026-07-13"]
            )
            self.assertEqual(code, 0)
            self.assertIn("No reviews due", out)

    def test_mistake_creates_entry(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            code, out, _ = self._run([
                "mistake", "--state", str(path), "--as-of", "2026-07-12",
                "--id", "thomas15e-5.3-17",
                "--source", "Thomas Calculus 15e, 5.3 #17",
                "--chapter", "5",
                "--topic", "definite-integral",
            ])
            self.assertEqual(code, 0)
            self.assertIn("created", out)
            entries = load_state(path)
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]["id"], "thomas15e-5.3-17")
            self.assertEqual(entries[0]["next_review"], date(2026, 7, 13))

    def test_mistake_resets_existing_entry(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            entry = new_mistake_entry(
                "thomas15e-5.3-17",
                "Thomas Calculus 15e, 5.3 #17",
                "5", "definite-integral",
                date(2026, 7, 1),
            )
            entry["interval_index"] = 2
            entry["next_review"] = compute_next_review(2, date(2026, 7, 1))
            save_state(path, [entry])
            code, out, _ = self._run([
                "mistake", "--state", str(path), "--as-of", "2026-07-15",
                "--id", "thomas15e-5.3-17",
                "--source", "Thomas Calculus 15e, 5.3 #17",
                "--chapter", "5",
                "--topic", "definite-integral",
            ])
            self.assertEqual(code, 0)
            self.assertIn("repeat", out)
            entries = load_state(path)
            self.assertEqual(entries[0]["interval_index"], 0)
            self.assertEqual(entries[0]["wrong_count"], 2)
            self.assertEqual(entries[0]["next_review"], date(2026, 7, 16))

    def test_pass_advances_interval(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            entry = new_mistake_entry(
                "thomas15e-5.3-17",
                "Thomas Calculus 15e, 5.3 #17",
                "5", "definite-integral",
                date(2026, 7, 1),
            )
            save_state(path, [entry])
            code, out, _ = self._run([
                "pass", "--state", str(path), "--as-of", "2026-07-02",
                "--id", "thomas15e-5.3-17",
            ])
            self.assertEqual(code, 0)
            self.assertIn("advanced", out)
            entries = load_state(path)
            self.assertEqual(entries[0]["interval_index"], 1)
            self.assertEqual(entries[0]["next_review"], date(2026, 7, 5))

    def test_pass_graduates_removes_entry(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            entry = new_mistake_entry(
                "thomas15e-5.3-17",
                "Thomas Calculus 15e, 5.3 #17",
                "5", "definite-integral",
                date(2026, 7, 1),
            )
            entry["interval_index"] = 3
            entry["next_review"] = compute_next_review(3, date(2026, 7, 1))
            save_state(path, [entry])
            code, out, _ = self._run([
                "pass", "--state", str(path), "--as-of", "2026-07-15",
                "--id", "thomas15e-5.3-17",
            ])
            self.assertEqual(code, 0)
            self.assertIn("graduated", out)
            self.assertEqual(load_state(path), [])

    def test_pass_missing_id_returns_error(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "review-state.yaml"
            code, _, err = self._run([
                "pass", "--state", str(path),
                "--id", "nonexistent",
            ])
            self.assertEqual(code, 2)
            self.assertIn("no entry", err)


def _sample_entry(
    interval_index: int = 0,
    next_review: date = date(2026, 7, 13),
    wrong_count: int = 1,
) -> dict:
    return {
        "id": "thomas15e-5.3-17",
        "source": "Thomas Calculus 15e, 5.3 #17",
        "chapter": "5",
        "topic": "definite-integral",
        "wrong_count": wrong_count,
        "last_attempt": date(2026, 7, 12),
        "next_review": next_review,
        "interval_index": interval_index,
    }


if __name__ == "__main__":
    unittest.main()
