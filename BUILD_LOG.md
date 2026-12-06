# Build Log — Alarm Clock Resignation (fix round)

## What was wrong

The submitted entry only printed the resignation letter to stdout. It never
wrote any file, so there was no `/output/entry.txt` for the judge to read.
Result: the entry scored NULL in round 1 and again in round 2, even though
the letter itself existed — the judge simply had nothing to evaluate.

## What this rebuild changes

- `main.py` rewritten from scratch (stdlib only, no third-party imports).
- The program now creates `/output` with `os.makedirs(exist_ok=True)` and
  writes exactly one line — the resignation letter — to
  `/output/entry.txt`. Nothing else is written; there is no print-only path.
- The letter itself is a fresh line, composed for this round: the clock
  resigns after years of 6 a.m. wake-ups without a single thank-you,
  effective immediately, refusing to snooze the decision.
- README updated to describe the fix; LICENSE, owner.json and .gitignore
  rewritten fresh alongside.

## Verification

- Line is a single line, 153 characters (limit 199).
- `main.py` writes only `/output/entry.txt`; no other output path exists.
- Local grader simulation to be run by the top-level run before submit.
