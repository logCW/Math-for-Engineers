---
name: session-log
description: Record a math study session and process mistakes. Use whenever the user reports what they solved (right or wrong), asks to process the inbox, or attaches a picture of their work. Triggers (Korean) include "오답 정리해줘", "inbox 처리해줘", "오늘 5.3 12번부터 20번 풀었고 17번 틀렸어", and "이거 틀렸어" alongside an image. Triggers (English) include "log my session", "process inbox", "I got X.Y #N wrong", "record my mistakes", and any image dropped into the conversation with a "here's my work" framing. Handles both `inbox/` images and images attached directly to the chat.
---

# session-log

Records every attempted problem for the session. Correct answers get one row
in `problem-repository/chNN/log.md`. Wrong answers additionally produce a
durable `mistakes/chNN/{id}.md` entry and enter the spaced-repetition queue.

## Rules

- All repo content is written in **English** — log rows, mistake bodies, and
  commit messages. Conversation with the user follows the user's language.
- **All math expressions must be written in LaTeX**, not plain text or Unicode.
  Inline: `$…$`. Display: `$$…$$`. Examples:
  - `$\lim_{x \to -2^{-}} \frac{|x+2|}{x+2}$` not `lim_{x→−2⁻} |x+2|/(x+2)`.
  - `$5t^3 - 3t^5$` not `5t³ − 3t⁵`.
  - `$-x^2 + 3$` not `-x² + 3`.
  - Averages: `$\text{avg}(f)$` per the repo convention.
  This applies inside every field — `Where`, `Why`, `Lesson` — of the mistake
  entry, and to any expression referenced in `notes/` or `blog-drafts/`.
  Unicode superscripts and hand-typed operators render poorly in Markdown and
  are hard to grep — LaTeX is the source of truth.
- Never auto-confirm the mistake taxonomy — always show your draft and ask
  the user before writing anything.
- **A correct final answer that came from flawed reasoning is still a
  mistake.** Classify it as `concept` (unless the flaw is purely arithmetic).
  Do not let a matching answer paper over broken logic — that is the point
  of this system.
- **The `Why` field must name the specific wrong thought the user actually
  had, not re-derive the correct answer.** See step 2 for the rule and
  examples. If a draft `Why` reads like a mini-solution, it's invalid — rewrite
  it before showing the user.
- If a problem's source (textbook edition, section, and number) can't be
  identified from the image or user, **ask before writing anything**. Source
  is required for the mistake filename and the review-state ID.
- All `review-state.yaml` changes must go through `scripts/select_problems.py`.
  Do not hand-edit that file.
- End every session with a commit and push. If push fails, surface the error
  to the user — do not silently ignore.

## Mistake taxonomy (fixed — 4 values; do not invent new ones)

| Value | Meaning |
|-------|---------|
| `calculation` | Sign, arithmetic, or algebra slip |
| `concept` | Misunderstood a definition or concept |
| `misread` | Misread a condition of the problem |
| `no-approach` | Didn't know the method |

## Problem ID format

`thomas15e-{section}-{number}` — for example, `thomas15e-5.3-17`. The chapter
folder derived from this is `ch{NN}` (two-digit, zero-padded), e.g. `ch05`.

## Flow

Follow the steps in order. Do not skip step 3.

### 0 — Collect the session

Confirm with the user (or infer clearly from their message):

- Which chapter and section(s)?
- Which problems were attempted?
- Which were correct, which were wrong?
- Are there images in `inbox/` or attached to this conversation?

For each image whose source you can't confidently identify, ask before
proceeding.

### 1 — Read images

Read every image (in `inbox/` or attached to the conversation) with the Read
tool. For each wrong problem, locate the specific step where the reasoning
broke.

### 2 — Draft mistake analyses

For each problem where the answer is wrong OR the reasoning is flawed
(even if the answer happens to be right), draft:

- **Mistake type** — one of the 4 taxonomy values. Correct answer with a
  logical flaw defaults to `concept`.
- **Where** — which specific step of the solution the flaw sits in.
- **Why** — one to two sentences naming the **specific wrong belief or
  step the user actually followed**. **This is the field most often gotten
  wrong — read the rule below.**
- **Lesson** — what to do differently next time, one sentence.
- **Topic** — short kebab-case tag (e.g. `definite-integral`, `chain-rule`,
  `partial-fractions`, `one-sided-limits`). Used for the `topic` field in
  `review-state.yaml`.

**`Why` field rule.** A `Why` must describe the wrong thought process the
user actually had — the false assumption, the missed case, the invalid
substitution — not a re-derivation of the correct answer.

- Bad: *"The sign of x+2 flips for x → −2⁻, so the limit is −1, not 1."*
  This just states the correct calculation. It doesn't say what the user
  believed instead.
- Good: *"You rewrote |x+2|/(x+2) as (x+2)(x+2)/(x+2)² = 1, treating |x+2|
  as if it could be replaced by (x+2) through an algebraic identity. That
  silently assumes x+2 > 0 — you never split by the sign of x+2."*
  This names the specific false step the user took.

Ask yourself before showing the draft: *if I removed all references to
"you", would this read like a correct textbook solution?* If yes, the `Why`
is invalid — rewrite it to identify the concrete false belief.

### 3 — Confirm with the user

Present your drafts. Ask the user to confirm or correct the taxonomy and the
root cause **before** you write anything to disk. Revise and re-confirm until
they approve.

Two extra checks at this stage:

- If a final answer was correct but you saw a flawed step, flag it and propose
  recording it as a `concept` mistake. Do not silently mark it ✓.
- Sanity-check each `Why` against the rule in step 2 — if it just re-derives
  the correct answer, rewrite before presenting.

### 4 — Update `review-state.yaml`

For each confirmed wrong problem run the deterministic script:

```bash
python scripts/select_problems.py mistake \
  --id thomas15e-{section}-{number} \
  --source "Thomas Calculus 15e, {section} #{number}" \
  --chapter {N} \
  --topic {topic}
```

The script creates a new entry if the id is unknown, or on repeat resets the
interval and increments `wrong_count`. It prints what it did.

### 5 — Write / append the mistake file

Path: `mistakes/chNN/{id}.md`. Create `mistakes/chNN/` and
`mistakes/chNN/images/` if they don't exist.

Before writing: every math expression in `Where`, `Why`, and `Lesson` must be
in LaTeX (`$…$` inline, `$$…$$` display). No plain-text `^`, no Unicode
superscripts like `²`, `³`, no `√`. If your draft has any, LaTeX-ify it first.

If the file doesn't exist yet, start with:

```markdown
# {id}
**Source:** Thomas Calculus 15e, {section} #{number}
```

Then append (or, on first write, add) a dated section:

```markdown

## YYYY-MM-DD
- **Mistake type:** {calculation|concept|misread|no-approach}
- **Where:** ...
- **Why:** ...
- **Lesson:** ...
- **Image:** [work](images/YYYY-MM-DD-{id}.png)
```

Use today's date, or the session date if the user is logging an older
session.

### 6 — Move the image

Move each processed image out of `inbox/` and into `mistakes/chNN/images/`,
renamed to `YYYY-MM-DD-{id}.{ext}` (preserve the original extension). Use
`mv` (images in `inbox/` are untracked; the destination will be picked up
when you stage).

If the image was attached directly to the conversation (no `inbox/` path),
save it straight to `mistakes/chNN/images/YYYY-MM-DD-{id}.{ext}`.

### 7 — Append `log.md` rows

For **every** attempted problem (right or wrong), append one row to
`problem-repository/chNN/log.md`. Create the file with this header if
missing:

```markdown
# Chapter N — Problem Log

| Date | Problem | Result | Note |
|------|---------|--------|------|
```

Row conventions:

- Correct: `| YYYY-MM-DD | X.Y #N | ✓ | — |`
- Wrong: `| YYYY-MM-DD | X.Y #N | ✗ {type} | [mistake log](../../mistakes/chNN/{id}.md) |`

Review-pass rows (`(review n/4)`) and `graduated` rows are the
`daily-problems` skill's job — do not add them here.

### 8 — Commit and push

Stage everything you created or modified this session.

Commit message:

- One mistake recorded: `mistake: {id} ({type})`.
- Multiple mistakes: use the first `{id} ({type})` as the subject; list the
  rest in the body.
- No mistakes (all correct): `log: ch{N} session YYYY-MM-DD` — `N` is the
  chapter number with no zero-padding. If a session spans multiple chapters,
  use the primary one.

Then `git push`. If the push fails, tell the user the error output.

## Reference

- `scripts/select_problems.py` — deterministic spaced-repetition operations.
  Subcommands: `list` (default), `mistake`, `pass`. Never re-implement the
  interval math elsewhere.
- `problem-repository/review-state.yaml` — active spaced-repetition queue
  (auto-managed).
- `mistakes/chNN/{id}.md` — durable per-problem mistake history.
- `problem-repository/chNN/log.md` — per-chapter session log.
