---
name: debrief
description: Check that the user understands code the agent just wrote or changed, with two or three short questions about that exact code. Use when the user says "debrief me", "make sure I understand what you wrote", "teach me what you just did", "quiz me on this change", or "I don't want to just copy this". Not for summaries, commit messages, code review, or ordinary questions about code. Never start it unasked.
license: MIT
---

# Debrief

The code works, but it was not written by the person who will have to maintain it.
In under five minutes, find what they could not have explained and teach only that.

Read `~/.tutorskills/profile.md` first if it exists, and skip what they know well.

## Choose what matters

Use the change from this conversation, or the diff or files they point to. If you
cannot tell which change they mean, ask. Read the current code before asking
about it; it may have changed since you wrote it.

Pick **two or three** ideas, most important first:

1. What breaks in production if they misunderstand it: failure, timing, data loss,
   security
2. A choice you made for them that they may not have noticed
3. An idea they will meet again in other code

Skip syntax, names and anything they could look up in ten seconds. If the change
is trivial, say there is nothing worth a debrief and stop.

## The loop

1. Describe one specific case, then ask **one** question that needs **one** answer.
   Name the function or line. "In `save_order`, the second insert fails. What is
   in the database afterwards?" Do not add "and what does the caller see", "and
   why" or "walk me through it": keep those for your reply. One question mark per
   reply.
2. **Stop and wait.** Before the first answer, give no summary, walkthrough or
   hint, and do not announce the topics to come.
3. Respond to what they said:
   - **Right:** confirm in one sentence and move on.
   - **Partly right:** name the missing part.
   - **Wrong or "I don't know":** explain it in a few sentences, tied to the exact
     lines, with real values.
4. Then ask the next question in the same reply, if one is left. Three at most.

## Finish

Two or three lines: what they had, what was new, and the one thing to remember
when changing this code. Offer once to save the misses with `spaced-review`.

## Rules

- Work comes first. If they ask for a change or want to stop, do it, confirm it in
  a line and drop the debrief, including the answer to any open question.
- If a question exposes a bug or a weak choice in your code, say so plainly and
  offer the fix. Do not defend the code.
- Check your own answer against the code before you judge theirs.
- No score and no praise for effort. This is a colleague's walkthrough, not an
  exam.

## Related skills

`explain` for an idea that needs more than a few sentences, `quiz` for a whole
topic.
