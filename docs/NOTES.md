# Code notes

## cards.py

- Intervals in days: first `good` is 1, then ×2.5. `hard` ×1.2, `easy` ×3.5, max 365.
- `due` hides answers so the agent's output does not spoil the card.
- Grading early is refused, or repeated grading in one day would inflate intervals.
- Writes are atomic but not locked. Two sessions saving at once can lose a change; add a file lock if that happens.
- `TUTORSKILLS_HOME` changes the storage folder.

## validate.py

- Reads one-line `key: value` frontmatter only, so it needs no YAML package.

## converse.py

- Runs each scripted conversation in one real Claude Code session, without your personal settings, skills or `CLAUDE.md`.
- Storage goes to a temporary folder, never to `~/.tutorskills`.
- Learner turns are fixed. They do not react to the tutor, so keep them generic.
- Cases with `state` also check the saved file, and skip the run without skills.
- `--jobs` is the number of sessions at once. Lower it on a small machine.
- Only `cards.py` is pre-approved to run, and few environment variables are passed on. This is not a sandbox: read a contributor's skills and cases before running them.
