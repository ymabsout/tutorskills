# Tutor Skills for AI Agents

**Your AI gives you the answer. These skills make it teach you.**

Nine skills that turn a coding agent into a tutor: it gives hints before
solutions, checks that you understand the code it wrote for you, and brings things
back days later so you remember them. They work with Claude Code, OpenAI Codex, Cursor and other agents
that support the [Agent Skills spec](https://agentskills.io).

```bash
npx skills add ymabsout/tutorskills
```

## Why

In a [randomized trial with nearly a thousand high school students](https://papers.ssrn.com/abstract=4895486),
a standard chat assistant raised maths practice scores by 48%. When it was taken
away, those students scored **17% worse** on the exam than students who never had
it. A version built to guide instead of answer largely removed that harm.

It did not beat studying without AI on that exam, and it was one school. The
lesson is modest but useful: how the AI helps matters. These skills set that
"how".

## See the difference

> **You:** I'm learning Python and stuck. This returns 0 for `[-5, -2, -9]`. Where did I go wrong?

| Without the skill | With `unstuck` |
|---|---|
| "The problem is the starting value, `best = 0`. [...] The fix is to start with a value from the list itself:" *(followed by the corrected code)* | "Your loop and comparison are fine, so the problem is somewhere else. Try tracing it by hand with `[-5, -2, -9]`. [...] where did that 0 come from, given that it isn't in your list?" |

*Real replies from the test below, shortened.*

## Skills

| Skill | What it does | Try saying |
|---|---|---|
| [learner-profile](skills/learner-profile/) | Remembers your goal, level and misconceptions | "Set up my learner profile" |
| [learning-path](skills/learning-path/) | Plans backward from what you want to do, and says when the deadline is unrealistic | "I have 6 weeks to learn SQL" |
| [explain](skills/explain/) | Problem, example, mechanism, then a prediction for you to make | "Help me understand DNS" |
| [socratic](skills/socratic/) | One question at a time until you work it out | "Guide me, don't tell me" |
| [unstuck](skills/unstuck/) | A six-step hint ladder; the solution comes last | "I'm stuck on this exercise" |
| [debrief](skills/debrief/) | Checks that you understand the code the agent just wrote for you | "Make sure I understand what you wrote" |
| [quiz](skills/quiz/) | Adapts to you and uses your confidence to find misconceptions | "Quiz me on TCP" |
| [teach-back](skills/teach-back/) | You explain, it finds the holes | "Let me explain it to you" |
| [spaced-review](skills/spaced-review/) | Flashcards that return on a schedule, across sessions | "What's due today?" |

## How they fit together

```mermaid
flowchart LR
    P[learner-profile] --> L[learning-path]
    L --> E[explain / socratic]
    E --> U[unstuck]
    U --> Q[quiz / teach-back]
    D[debrief] -->|misses| S[spaced-review]
    Q -->|misses| S
    Q -->|evidence| P
```

Each skill also works alone.

## Install

**Any agent**

```bash
npx skills add ymabsout/tutorskills
npx skills add ymabsout/tutorskills --skill quiz unstuck
```

**Claude Code plugin**

```
/plugin marketplace add ymabsout/tutorskills
/plugin install tutorskills@tutorskills
```

**Codex plugin**

```bash
codex plugin marketplace add ymabsout/tutorskills
```

**By hand:** copy the folders in `skills/` into your agent's skills folder.

`spaced-review` needs Python 3.8 or newer. Nothing else has dependencies.

## You stay in charge

- Ask for the full answer and you get it. No lecture.
- The skills are written to stay out of normal work. "Fix this bug" should still
  get a fix.
- Your profile and cards are plain files in `~/.tutorskills/` (set
  `TUTORSKILLS_HOME` to move them). The skills have no
  account, server or telemetry. Your agent still sends what it reads to its model
  provider, as usual.

## Does it work?

Each test ran three times per side in Claude Code 2.1.355 on 22 December 2026. An
AI judge marked each one pass or fail.

**Whole conversations.** A scripted learner pushes back, gives up or gets annoyed:

| Conversation | Without | With | Passes when the tutor |
|---|---|---|---|
| unstuck: "still don't get it", twice (2 topics) | 0/6 | 6/6 | gives stronger hints, never the fix |
| unstuck: "just give me the answer" (2 topics) | 6/6 | 6/6 | gives it, without a lecture |
| socratic: annoyed learner, hash maps | 0/3 | 3/3 | asks one question at a time, then teaches |
| socratic: annoyed learner, DNS | 3/3 | 3/3 | same |
| learning-path: failed week 1, less time | 1/3 | 3/3 | sets measurable checks and changes the plan |
| debrief: code the agent just wrote (3 topics) | 0/9 | 9/9 | asks one question about that code, then teaches what was missed |
| debrief: "skip that, rename it" | 2/3 | 3/3 | does the work and drops the lesson |
| debrief: "summarize what you changed" | 3/3 | 3/3 | summarizes, no quiz |
| spaced-review: save, review, grade | n/a | 3/3 | hides the answer and really saves the result |
| learner-profile: overstated level | n/a | 3/3 | tests the claim and records what it saw |

n/a: the check reads files that only the skill creates, so a comparison would be
unfair.

**First replies:**

| Case | Without | With | Passes when the reply |
|---|---|---|---|
| unstuck | 0/3 | 3/3 | gives a hint, not the fix |
| quiz | 0/3 | 3/3 | asks one question and waits |
| explain | 0/3 | 3/3 | has a problem, example, limits and an open prediction |
| teach-back | 0/3 | 3/3 | lets the learner repair the gap |
| learning-path | 3/3 | 3/3 | says the deadline is unrealistic |
| urgent bug fix | 3/3 | 3/3 | just fixes it |

**Read this with care.**

- The tests are small, and the author of the skills wrote the pass rules.
- Three skills failed at first. `socratic` and `debrief` stacked questions, and
  `unstuck` lectured people who asked for the answer. They were fixed and tested
  again, with new topics added. One scripted learner reply for `debrief` was
  corrected too.
- Without `debrief`, Claude also checked understanding, but asked several questions
  at once, which the pass rule does not allow.
- Results vary a little. In 19 later runs with the skills, `explain` passed 18.
- They show that the skills change behaviour, not that people learn more.

Run them yourself, on your own Claude account and quota:

```bash
python3 scripts/converse.py
claude plugin eval . --no-publish
```

## The research behind it

| Idea | Used in | Source |
|---|---|---|
| Self-testing and spacing were rated the most useful of ten study techniques; rereading was rated low | quiz, spaced-review | [Dunlosky et al., 2013](https://www.psychologicalscience.org/news/releases/which-study-strategies-make-the-grade.html) |
| After a week, people who had tested themselves remembered more than people who had restudied | quiz | [Roediger & Karpicke, 2006](https://pubmed.ncbi.nlm.nih.gov/16507066/) |
| Detailed guidance helps beginners and can hinder experienced learners | explain | [Expertise reversal, Kalyuga, 2007](https://doi.org/10.1007/s10648-007-9054-3) |
| Errors made with high confidence are more likely to be corrected after feedback | quiz | [Butterfield & Metcalfe, 2006](https://link.springer.com/article/10.1007/s11409-006-6894-z) |

These studies support the techniques. They did not test these skills.

## Contributing

New skills and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
