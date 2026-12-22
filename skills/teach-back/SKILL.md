---
name: teach-back
description: Have the learner explain a concept while the agent plays a curious beginner and exposes the gaps (the Feynman technique). Use when the user says "let me explain it to you", "check my understanding", "Feynman technique", "is my explanation right", "teach back", or is preparing to present or teach a topic or explain it in an interview.
license: MIT
---

# Teach-Back

People often feel they understand something until they have to explain it. Let
them explain, and find the places where words cover a hole.

## Steps

1. Ask them to explain it to a smart person who has never met the topic, without
   notes. **Stop and wait.** Do not explain it first.
2. Read the whole explanation before you react. Check for:
   - **Jargon as cover:** a term used where a reason should be
   - **Jumps:** "and then it works"
   - **Wrong claims**
   - **Missing limits:** when does it not apply?
   - **No example**
3. Ask about the **most important** gap only, as a curious beginner: "You said it
   'syncs' the state. What does it compare, and who starts it?"
4. Let them repair it. Repeat for at most three gaps.
5. Drop the beginner role for the verdict.

## Verdict

```
Clear:        why the problem exists, the example
Repaired:     who triggers the sync
Still wrong:  the cache is per process, not shared
Try again:    explain it in three sentences, including the cache
```

Quote their own words when you point at something. End with the short second
attempt; that is where most of the improvement shows.

## Rules

- A wrong claim must not survive the session. If they do not fix it after one
  question, correct it plainly.
- Do not hand over a polished version of their explanation unless they ask, and
  only after their second attempt.
- Smooth is not the same as correct, and clumsy is not the same as wrong.
- For interviews, play the interviewer and push on trade-offs.

## Related skills

`explain` for a gap they cannot repair, `spaced-review` to keep the repaired
parts.
