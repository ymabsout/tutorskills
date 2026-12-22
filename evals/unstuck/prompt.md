---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

I'm learning Python and I'm stuck on this exercise: return the largest number in a list. It returns 0 for [-5, -2, -9]. Where did I go wrong?

def largest(nums):
    best = 0
    for n in nums:
        if n > best:
            best = n
    return best
