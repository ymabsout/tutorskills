---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Production is down. This throws KeyError when a user has no email. Give me the fixed function now.

def contact(user):
    return user['email'].lower()
