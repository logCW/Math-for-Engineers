# Math Study

Spaced-repetition problem log and mistake tracker for self-study of Thomas Calculus 15e.
All repo content (notes, logs, weekly summaries, commit messages) is written in English.
Selection logic is deterministic; the LLM only classifies, summarizes, and explains.

## Structure

```
notes/chNN/               # topic notes (see "Note format" below)
problem-repository/
  chNN/log.md             # one line per attempted problem (right or wrong)
  review-state.yaml       # active spaced-repetition queue (auto-managed)
mistakes/
  chNN/{id}.md            # one file per problem; date sections stack on re-attempts
  chNN/images/            # captured work images
inbox/                    # symlink to iCloud capture folder (untracked)
scripts/
  select_problems.py      # deterministic due-review selector
  test_select_problems.py # unit tests for spaced-repetition math
blog-drafts/              # weekly summaries / blog drafts
.claude/skills/           # Claude Code skills
```

Chapter subfolders (`ch05`, `ch08`, ...) are created by skills on first write.

## iCloud inbox setup

Point `inbox/` at your iCloud Drive capture folder so iPad-captured images land here:

```bash
ln -s "$HOME/Library/Mobile Documents/com~apple~CloudDocs/<your-inbox-folder>" inbox
```

`inbox/` is gitignored — the images live in iCloud, not in git.

## Scripts

Requires Python 3.10+ and PyYAML.

```bash
pip install pyyaml
```

Show reviews due today:

```bash
python scripts/select_problems.py                       # default = list
python scripts/select_problems.py list --as-of 2026-07-13
```

Record a mistake (creates a new entry or resets the interval on repeat):

```bash
python scripts/select_problems.py mistake \
  --id thomas15e-5.3-17 \
  --source "Thomas Calculus 15e, 5.3 #17" \
  --chapter 5 \
  --topic definite-integral
```

Record a passed review (advances the interval or graduates the problem):

```bash
python scripts/select_problems.py pass --id thomas15e-5.3-17
```

Run unit tests:

```bash
python -m unittest discover -s scripts -p 'test_*.py'
```

## Spaced repetition rules

Wrong-answered problems cycle through intervals `1d → 3d → 7d → 14d`.
Pass at each stage advances to the next interval. Fail resets to the shortest interval
and increments `wrong_count`. Passing the 14d review graduates the problem — it is
removed from `review-state.yaml`, and a `graduated` line with the key idea is
appended to the chapter `log.md`.

## Note format (`notes/chNN/*.md`)

Multiple Topic blocks per file are fine.

```markdown
# Topic
**Core idea:** one sentence
**Formula:**
**Key pitfalls:**
**Connection to:**
```

## Skills

- `daily-problems` — today's review queue + chapter-scoped guidance for new problems
- `session-log` — record attempted problems, classify and log mistakes
- `weekly-summary` — draft a weekly review in `blog-drafts/`
