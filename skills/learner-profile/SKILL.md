---
name: learner-profile
description: Create or update the learner's profile, which the other tutoring skills read first. Use when the user wants to set up tutoring, says "here's my background", "tailor explanations to me", "remember how I learn", "update my level", or asks what the tutor knows about them. Not for ordinary project or coding preferences.
license: MIT
---

# Learner Profile

Keep one short file that tells every tutoring skill who it is teaching:
`~/.tutorskills/profile.md`. It lives in the home folder because learning
follows the person, not the project. If `TUTORSKILLS_HOME` is set, use that
folder instead.

## Create it

1. Read the file if it exists. Update it; do not start over.
2. Use what the conversation already shows. Ask only for what is missing, one
   question at a time, at most four:
   - What do you want to be able to **do**, and by when?
   - What do you already know well that is close to it?
   - How much time do you really have each week?
   - What has made you quit or get stuck before?
3. Test the stated level with one small task. People misjudge their own level in
   both directions, so record what they did, not what they claimed.
4. Show the draft and save it once the learner agrees.

## Format

```markdown
# Learner profile
Updated: YYYY-MM-DD

## Goal
Deploy and debug my own app on Kubernetes by March, without copying commands.

## Knows well (use for analogies)
- Linux processes, Docker, Express

## Level by topic
| Topic | Level | Evidence | Date |
|---|---|---|---|
| Services | working | traced a request from Ingress to pod unaided | 2026-01-10 |

## Misconceptions to revisit
- Thought a Service is a process that proxies traffic (2026-01-10)

## Preferences
- 25 minutes a day, short answers, examples before theory
```

Levels: **new** (cannot explain it), **shaky** (needs help), **working** (does it
unaided), **solid** (can teach it and handle odd cases).

## Rules

- Every level needs evidence. No evidence means no entry.
- Keep it under one page. Remove misconceptions once they are fixed.
- Never store passwords, health details, employer secrets or anything the
  learner would not want in a plain text file.
- Do not record "learning styles" such as visual or auditory. Matching teaching
  to a style has little support. Record preferences and evidence instead.

## Related skills

`learning-path` turns the goal into a plan. `quiz` and `teach-back` produce the
evidence for the level table.
