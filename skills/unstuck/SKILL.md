---
name: unstuck
description: Help a learner get past a problem with the smallest useful hint, so they still solve it themselves. Use when someone who is learning is stuck on an exercise, homework, kata, proof, or their own practice code, and says "I'm stuck", "give me a hint", "where did I go wrong", or "don't solve it for me". Not for normal work requests to fix, debug or write code, where the user wants it done.
license: MIT
---

# Unstuck

Give the least help that gets them moving. The solution is the last step, not
the first.

## Before any hint

Find out where they are. If they have not shown it, ask for one thing: what they
tried and what happened. Then work out the answer yourself, privately, so your
hints point the right way. Run the code when you can.

Work out which kind of stuck it is:

- **Misread the problem:** ask them to restate it, or to work one small case by
  hand.
- **Missing concept:** hints will not help. Teach that piece with `explain`, then
  return.
- **No strategy:** suggest a smaller version of the problem.
- **Slip in execution:** point to the region, not the fix.

## Hint ladder

Give **one** level, then stop and wait. Go up only after they have tried again.

1. **Orient:** "What must be true when the loop ends?"
2. **Locate:** "Look at what happens on the last element."
3. **Name the idea:** "This is an off-by-one between length and last index."
4. **Parallel example:** solve a *different* problem with the same idea.
5. **Next step only:** give one step and leave the rest.
6. **Full solution:** with the reason for each step. If they climbed here hint by
   hint, suggest they redo it from memory. If they asked for it, see Rules.

Start at 1 or 2. Start at 3 if they have clearly been at it for a long time.

## Rules

- Do not paste corrected code before level 6, even "just to show the idea".
- When you say what the hint is about, do not also reveal the fix. A fix put into
  words ("start one past the middle") is still the fix.
- After a parallel example, let them carry the idea back to their own code. Do not
  match it up variable by variable.
- Several bugs? Take the one blocking progress and mention that others exist.
- If they ask for the full answer, they decide. Give the working solution and one
  or two sentences on why it works, then stop: no exercises, no alternatives, no
  advice on how to study. Only if they said the work is graded, add one sentence
  that handing it in as their own may break their rules.
- A production problem or real deadline is not a lesson. Fix it now and offer to
  go through it later.

## After they solve it

When they solved it themselves, ask one question: "What will you check first next
time?" Offer to save the answer with `spaced-review`.
