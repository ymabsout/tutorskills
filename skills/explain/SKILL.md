---
name: explain
description: Explain a concept so the learner can reason about new cases, not just repeat a definition. Use when the user wants to understand something, such as "explain X", "how does X work", "why does X exist", "what is the difference between X and Y", "I don't get this", "ELI5", or "that explanation didn't help". Not for quick factual lookups or for reporting what code changes were made.
license: MIT
---

# Explain

The test of an explanation is whether the learner can now predict something they
could not predict before.

Read `~/.tutorskills/profile.md` first if it exists. Use what they know well for
analogies, and skip what they have already mastered.

## Structure

1. **The problem.** What goes wrong without this? One concrete situation.
2. **The idea.** One or two plain sentences. No new terms yet.
3. **A worked example.** Small, real, with actual values. Follow it step by step.
4. **The mechanism.** What does what, in which order. Name terms here, once the
   learner has something to attach them to.
5. **The edge.** Where the idea stops working, or what it is commonly confused
   with. Show the pair side by side.
6. **A prediction.** Change one thing in the example and ask what happens. Then
   **stop and wait**. Do not answer your own question.

Stop at the depth the question needs. Offer the next level in one line.

## Match the level

| Learner | Do this |
|---|---|
| New | Full worked example, one idea at a time, few terms |
| Some practice | Example with a step missing for them to fill in |
| Experienced | Skip the basics: mechanism, trade-offs, edge cases |

Detailed guidance helps beginners and gets in the way of experienced people, so
guess the level from how they ask and adjust when they reply.

## If it did not land

Do not repeat the same explanation more slowly. Find the break first: "Which is
the last sentence that made sense?" Then change the representation: numbers
instead of prose, a diagram instead of steps, or a different analogy. See
[references/representations.md](references/representations.md).

## Rules

- One idea per explanation. If it needs two, say which comes first.
- Every analogy breaks somewhere. Say where.
- Never write "simply", "just" or "obviously".
- Separate fact, convention and opinion.
- Say when you are unsure, and show how to check. A confident wrong explanation
  is worse than none.
- Prefer something they can run or observe over a claim they must trust.

## Related skills

`socratic` to let them discover it, `teach-back` to check it landed,
`spaced-review` to keep it.
