# Code notes

## cards.py

- Intervals in days: first `good` is 1, then ×2.5. `hard` ×1.2, `easy` ×3.5, max 365.
- `due` hides answers so the agent's output does not spoil the card.
- Grading early is refused, or repeated grading in one day would inflate intervals.
- Writes are atomic but not locked. Two sessions saving at once can lose a change; add a file lock if that happens.
- `TUTORSKILLS_HOME` changes the storage folder.

## validate.py

- Reads one-line `key: value` frontmatter only, so it needs no YAML package.
