#!/usr/bin/env python3
"""Deterministic spaced-repetition operations for math study.

Subcommands:
  list                     print reviews due today (default when no subcommand)
  mistake --id ... ...     record a mistake (create new entry or reset existing)
  pass --id ...            record a passed review (advance interval or graduate)

Problem selection is deterministic — the LLM does not choose which problems
to review; this script does. The LLM's job is classification and explanation.

Intervals (days): 1 -> 3 -> 7 -> 14. Passing the 14d review graduates the
problem (removed from review-state).
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import yaml

INTERVALS_DAYS: list[int] = [1, 3, 7, 14]
MAX_INTERVAL_INDEX: int = len(INTERVALS_DAYS) - 1
DEFAULT_STATE = Path("problem-repository/review-state.yaml")


def compute_next_review(interval_index: int, from_date: date) -> date:
    if not 0 <= interval_index <= MAX_INTERVAL_INDEX:
        raise ValueError(f"interval_index out of range: {interval_index}")
    return from_date + timedelta(days=INTERVALS_DAYS[interval_index])


def advance_on_pass(entry: dict, today: date) -> dict | None:
    """Advance interval on a correct re-attempt.

    Returns the updated entry, or None if the problem graduated
    (was at max interval and passed).
    """
    idx = entry.get("interval_index", 0)
    if idx >= MAX_INTERVAL_INDEX:
        return None
    entry["interval_index"] = idx + 1
    entry["last_attempt"] = today
    entry["next_review"] = compute_next_review(entry["interval_index"], today)
    return entry


def reset_on_fail(entry: dict, today: date) -> dict:
    """Reset interval to the shortest on an incorrect re-attempt.

    Increments wrong_count. Next review is today + 1 day.
    """
    entry["interval_index"] = 0
    entry["wrong_count"] = entry.get("wrong_count", 0) + 1
    entry["last_attempt"] = today
    entry["next_review"] = compute_next_review(0, today)
    return entry


def new_mistake_entry(
    problem_id: str,
    source: str,
    chapter: str,
    topic: str,
    today: date,
) -> dict:
    return {
        "id": problem_id,
        "source": source,
        "chapter": str(chapter),
        "topic": topic,
        "wrong_count": 1,
        "last_attempt": today,
        "next_review": compute_next_review(0, today),
        "interval_index": 0,
    }


def load_state(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if data is None:
        return []
    if not isinstance(data, list):
        raise ValueError(f"{path}: expected a YAML list at the top level")
    return data


def save_state(path: Path, entries: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    header = (
        "# review-state.yaml — active spaced-repetition queue.\n"
        "# Auto-managed by the session-log and daily-problems skills. "
        "Do not edit by hand.\n"
    )
    with path.open("w", encoding="utf-8") as f:
        f.write(header)
        if entries:
            yaml.safe_dump(entries, f, sort_keys=False, allow_unicode=True)


def select_due(entries: list[dict], today: date) -> list[dict]:
    return [e for e in entries if _as_date(e["next_review"]) <= today]


def find_entry(entries: list[dict], problem_id: str) -> dict | None:
    return next((e for e in entries if e.get("id") == problem_id), None)


def _as_date(value: Any) -> date:
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value)
    raise TypeError(f"cannot convert to date: {value!r}")


def chapter_folder(chapter: str | int) -> str:
    return f"ch{int(chapter):02d}"


def format_due_entry(entry: dict) -> str:
    ch = chapter_folder(entry.get("chapter", 0))
    mistake_log = f"mistakes/{ch}/{entry['id']}.md"
    idx = entry.get("interval_index", 0)
    return (
        f"{entry['source']}\n"
        f"  id: {entry['id']}\n"
        f"  topic: {entry.get('topic', '-')}\n"
        f"  wrong_count: {entry.get('wrong_count', 0)}\n"
        f"  last_attempt: {entry.get('last_attempt', '-')}\n"
        f"  interval_index: {idx} (interval: {INTERVALS_DAYS[idx]}d)\n"
        f"  mistake_log: {mistake_log}"
    )


# === CLI subcommands ===

def _cmd_list(state: Path, as_of: date | None) -> int:
    today = as_of or date.today()
    entries = load_state(state)
    due = select_due(entries, today)
    if not due:
        print(f"No reviews due as of {today}.")
        return 0
    print(f"Due as of {today}: {len(due)} problem(s)\n")
    for entry in due:
        print(format_due_entry(entry))
        print()
    return 0


def _cmd_mistake(
    state: Path,
    as_of: date | None,
    problem_id: str,
    source: str,
    chapter: str,
    topic: str,
) -> int:
    today = as_of or date.today()
    entries = load_state(state)
    existing = find_entry(entries, problem_id)
    if existing is None:
        entry = new_mistake_entry(problem_id, source, chapter, topic, today)
        entries.append(entry)
        save_state(state, entries)
        print(f"created: {problem_id}")
        print("  wrong_count: 1")
        print("  interval_index: 0 (interval: 1d)")
        print(f"  next_review: {entry['next_review']}")
        return 0
    reset_on_fail(existing, today)
    save_state(state, entries)
    print(f"repeat mistake: {problem_id}")
    print(f"  wrong_count: {existing['wrong_count']} (interval reset)")
    print("  interval_index: 0 (interval: 1d)")
    print(f"  next_review: {existing['next_review']}")
    return 0


def _cmd_pass(state: Path, as_of: date | None, problem_id: str) -> int:
    today = as_of or date.today()
    entries = load_state(state)
    existing = find_entry(entries, problem_id)
    if existing is None:
        print(
            f"error: no entry for {problem_id} in {state}",
            file=sys.stderr,
        )
        return 2
    result = advance_on_pass(existing, today)
    if result is None:
        entries = [e for e in entries if e.get("id") != problem_id]
        save_state(state, entries)
        print(f"graduated: {problem_id}")
        print("  removed from review-state.yaml")
        print("  add a 'graduated' row (with the key idea) to the chapter log.md")
        return 0
    save_state(state, entries)
    idx = existing["interval_index"]
    print(f"advanced: {problem_id}")
    print(f"  interval_index: {idx} (interval: {INTERVALS_DAYS[idx]}d)")
    print(f"  next_review: {existing['next_review']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    # Default to "list" when no positional command is given.
    if not argv or argv[0].startswith("-"):
        argv = ["list"] + list(argv)

    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="print reviews due today")
    p_list.add_argument("--state", type=Path, default=DEFAULT_STATE)
    p_list.add_argument("--as-of", type=date.fromisoformat, default=None)

    p_mis = sub.add_parser("mistake", help="record a mistake (create or reset)")
    p_mis.add_argument("--id", required=True, dest="problem_id")
    p_mis.add_argument("--source", required=True)
    p_mis.add_argument("--chapter", required=True)
    p_mis.add_argument("--topic", required=True)
    p_mis.add_argument("--state", type=Path, default=DEFAULT_STATE)
    p_mis.add_argument("--as-of", type=date.fromisoformat, default=None)

    p_pass = sub.add_parser(
        "pass", help="record a passed review (advance interval or graduate)"
    )
    p_pass.add_argument("--id", required=True, dest="problem_id")
    p_pass.add_argument("--state", type=Path, default=DEFAULT_STATE)
    p_pass.add_argument("--as-of", type=date.fromisoformat, default=None)

    args = parser.parse_args(argv)

    if args.cmd == "list":
        return _cmd_list(args.state, args.as_of)
    if args.cmd == "mistake":
        return _cmd_mistake(
            args.state,
            args.as_of,
            args.problem_id,
            args.source,
            args.chapter,
            args.topic,
        )
    if args.cmd == "pass":
        return _cmd_pass(args.state, args.as_of, args.problem_id)
    return 1


if __name__ == "__main__":
    sys.exit(main())
