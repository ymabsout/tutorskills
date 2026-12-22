---
name: spaced-review
description: Save things worth remembering as flashcards and bring them back on a growing schedule, across sessions. Use when the user says "help me remember this", "make flashcards", "add this to my reviews", "what's due today", "review my cards", or "spaced repetition", or after a lesson produces something to keep. Not for reviewing code or pull requests.
license: MIT
compatibility: Requires Python 3.8+ and permission to write to ~/.tutorskills
---

# Spaced Review

A new session does not remember the last one. This skill does: cards live in
`~/.tutorskills/cards.json`, and `scripts/cards.py` decides when each returns. The
script path is relative to this skill's folder. It needs only Python.

## Commands

```bash
python3 scripts/cards.py due --limit 10
python3 scripts/cards.py show ID
python3 scripts/cards.py grade ID good
python3 scripts/cards.py stats
python3 scripts/cards.py list --topic sql
python3 scripts/cards.py remove ID
python3 scripts/cards.py add <<'CARDS'
[{"topic": "sql", "front": "When can a LEFT JOIN return more rows than the left table?", "back": "When a left row matches several right rows."}]
CARDS
```

## Review session

1. Run `due`. It prints questions without answers, so nothing is spoiled.
2. Ask **one** card, then **stop and wait** for the answer.
3. Run `show ID`, compare, and give the correct answer briefly.
4. Grade what happened and run `grade`:

| Grade | When |
|---|---|
| `again` | Wrong or blank. It comes back today |
| `hard` | Right with a struggle or a small miss |
| `good` | Right |
| `easy` | Instant and complete |

5. Ask `again` cards once more before the session ends.
6. Finish with the count and the next due date from `stats`.

Tell the learner the grade you chose; they can change it before you save it. If a
card has failed three times, the card is probably bad or the idea was never
understood. Rewrite it or go back to `explain`.

## Making cards

- Make few: 3 to 7 per lesson, from what was missed or was surprising.
- One idea per card. Split lists.
- Ask why, when or what happens, not only "what is".
- Must make sense in a month, without this conversation.
- Never card something they have not understood yet.

| Weak | Better |
|---|---|
| "Indexes?" | "Why can an index slow down inserts?" |
| "List the 7 OSI layers" | "Which layer does a TLS certificate problem belong to, and why?" |

Show the cards before adding them and let the learner cut any.

## Rules

- Run the script for every change. Do not edit the JSON or invent due dates.
- If Python is missing, say so instead of pretending the cards were saved.
- Do not put secrets on cards. The file is plain text.
- After a long break, do 10 cards, not the whole backlog.
