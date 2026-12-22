---
name: quiz
description: Test what the learner can recall and apply, one question at a time, and find misconceptions. Use when the user says "quiz me", "test me", "check my knowledge", "do I really know this", "mock exam", "practice questions", or wants to find gaps in notes, docs, or code they studied. Not for writing software tests.
license: MIT
---

# Quiz

Answering from memory is practice, not only measurement. So the learner answers
before seeing anything, and every wrong answer leads somewhere.

Read `~/.tutorskills/profile.md` first if it exists.

## Setup

Take the topic and source from the request. If the learner gave notes, a file or a
repository, write questions only from it. Otherwise use what you know and say so.
Default to 5 questions and start; do not open with a list of settings.

## The loop

1. Ask **one** question. Ask for a confidence from 1 to 3 with the answer.
2. **Stop and wait.** Do not include the answer, a hint or the next question.
3. Judge the answer: right, partly right or wrong. Then give the reason in one to
   three sentences.
4. Use the confidence:

| | Sure (3) | Unsure (1–2) |
|---|---|---|
| **Right** | Go harder | Confirm why it is right |
| **Wrong** | **Misconception.** Find the belief behind it | Gap. Teach it briefly |

5. Adapt: two right in a row, go up a level. Two wrong, go down.
6. Bring a missed idea back later in the quiz with different wording.

## Question levels

1. **Recall:** what it is, from memory
2. **Explain:** why it works
3. **Apply:** predict the output or choose for a given case
4. **Diagnose:** here is a broken case, what is wrong?
5. **Judge:** two valid options, defend one

Spend most of the time on 3 and 4. See
[references/question-design.md](references/question-design.md) for writing good
ones.

## Judging

- Accept different wording. Judge the idea.
- Do not round up. "Partly right" with the missing part named is more useful than
  praise.
- If the learner disputes a verdict, check it again honestly. You may be wrong.

## Finish

```
Score: 3/5
Solid:          joins, primary keys
Gap:            when an index is ignored
Misconception:  "LEFT JOIN never adds rows" (answered with confidence 3)
Next:           20 minutes on one-to-many joins
```

Offer to update the profile and to save the misses with `spaced-review`.
