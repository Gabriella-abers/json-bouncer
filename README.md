# The JSON Bouncer 

A runnable Python implementation of the five-state DFA in the project outline.

## Alphabet and language
- Intent: `I_B` (booking) or `I_S` (support)
- Priority: `P_N` (normal) or `P_H` (high)
- Contact: `C_E` (email) or `C_P` (phone)

The DFA accepts exactly **intent → priority → contact**, one symbol from each group.

Examples:
- `I_B P_N C_E` — accepted
- `I_S P_H C_P` — accepted
- `P_N I_B C_E` — rejected (wrong order)
- `I_B P_N` — rejected (missing contact)
- `I_B P_N C_E C_P` — rejected (extra field)

## States
| State | Meaning |
|---|---|
| q0 | Start; expecting intent |
| q1 | Expecting priority |
| q2 | Expecting contact |
| q3 | Complete valid record; accepting |
| qdead | Trap state; invalid sequence |

Every undefined transition goes to `qdead`; `qdead` loops on all six symbols.

## Run
Requires Python 3.10+; no external packages.

```bash
python dfa.py I_B P_N C_E
python dfa.py P_N I_B C_E
python -m unittest discover -s tests -v
```

The test suite contains 20 unit tests.

## Scope
This implementation validates the project's abstract six-symbol sequence. It is not a general JSON parser, does not check factual correctness, and does not yet mask invalid tokens during live LLM generation. That can be explored as a future extension.

## GitHub description
A five-state Python DFA for validating structured AI-output sequences, with 20 automated unit tests.


