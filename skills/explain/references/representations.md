# Changing the representation

Pick by what the learner is missing.

| They say or show | Switch to |
|---|---|
| "It's too abstract" | One case with real values, traced line by line |
| "I follow each step but not the point" | The problem first: show the failure without it |
| "I mix up X and Y" | The same input through both, side by side |
| "I can't picture it" | ASCII diagram of the parts and what moves between them |
| "I get it but can't use it" | A finished example with the last step removed |
| "Why is it done this way?" | The obvious alternative and how it fails |

## Side by side

```
                 process        thread
own memory       yes            no, shared
crash affects    itself         the whole process
cost to start    higher         lower
```

## State over time

```
step   i   total   what happened
0      -   0       start
1      3   3       added 3
2      5   8       added 5
```

## Flow

```
browser --HTTPS--> proxy --HTTP--> app --SQL--> database
```

## Analogy check

Before using an analogy, finish both sentences. If you cannot, choose another.

- "It is like ___ because both ___."
- "It stops being like ___ when ___."
