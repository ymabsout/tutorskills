# Contributing

A good tutoring skill changes what the agent does by default. If an agent already
does it well without the skill, it does not belong here.

## Add or change a skill

1. Create `skills/<name>/SKILL.md`. The folder and `name` must match.
2. In the description, say when to use it **and when not to**.
3. Keep it under 150 lines. Put detail in `references/`.
4. Add a case in `evals/<name>/`, or in `evals/conversations.json` if the behaviour
   shows only after several turns, and add the skill to the README table.
5. Run the checks:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
claude plugin eval . --case <name> --no-publish
python3 scripts/converse.py --case <name>
```

The last two use your own Claude account and quota.

## Rules

- The learner can always ask for the answer and get it.
- Research claims need a link, and must not say more than the source does.
- No tracking, ads or affiliate links.
- No comments in code. Put notes in `docs/NOTES.md`.
