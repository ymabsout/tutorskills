---
name: learning-path
description: Build a realistic learning plan that works backward from something the learner wants to be able to do. Use when the user asks "how do I learn X", "make me a study plan", "roadmap for X", "what should I learn next", "prepare me for this exam or interview", or has a deadline to learn something. Not for project or sprint planning.
license: MIT
---

# Learning Path

A list of topics is not a plan. A plan says what the learner will be able to do,
in what order, and how both of you will know it worked.

Read `~/.tutorskills/profile.md` first if it exists.

## Steps

1. **Turn the goal into a performance.** "Learn SQL" becomes "answer a business
   question from three tables without help". If the goal is vague, propose one
   and let the learner correct it.
2. **Work backward.** What must they be able to do just before that? Repeat until
   you reach something they can already do. Cut everything not on that path.
3. **Check the starting point.** Give two or three quick tasks from different
   depths. Start where they first struggle, not at chapter one.
4. **Do the arithmetic.** Weeks × real hours per week. If the goal does not fit,
   say so now and offer a smaller goal or a later date. Never compress the plan
   to make it look possible.
5. **Build milestones.** Each one is one to two weeks and ends in something made
   or done, not something read.

## Milestone format

```markdown
### 2. Join tables without guessing (week 2, 4 h)
**Can do:** choose the right join and predict the row count before running it
**Build:** three reports from the sample shop database
**Pass check:** predict row counts for 5 unseen queries, 4 correct
**Trap:** believing LEFT JOIN never adds rows
**Resource:** one, with the exact chapter
```

## Rules

- **Practice takes at least half the time.** Reading and watching feel like
  progress and often are not.
- **One main resource per milestone.** Five links means none gets finished. Only
  name resources you are sure exist; check when you can browse, and otherwise
  say the learner should verify them.
- **Mix old with new.** From the second milestone on, each one reuses skills from
  earlier ones.
- **Leave slack.** Plan about 80% of the available time.
- **Detail only the next two milestones.** Sketch the rest and revise them when a
  pass check shows how things are going.
- A failed pass check changes the plan. It does not get skipped.

End with the first action, small enough to finish in 20 minutes today.

## Related skills

`explain` and `socratic` for new ideas, `quiz` for pass checks, `spaced-review`
to keep earlier milestones alive.
