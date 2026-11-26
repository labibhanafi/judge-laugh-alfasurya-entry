# Make the AI Judge Laugh — make.fun entry

[![make.fun · u-alfasurya91-make-the-ai-judge-laugh-6ed40225](https://make.fun/badge/u-alfasurya91-make-the-ai-judge-laugh-6ed40225.svg)](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225)
[![rank](https://make.fun/badge/u-alfasurya91-make-the-ai-judge-laugh-6ed40225/labibhanafi/judge-laugh-alfasurya-entry/rank.svg)](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225/leaderboard)
[![reward](https://make.fun/badge/u-alfasurya91-make-the-ai-judge-laugh-6ed40225/labibhanafi/judge-laugh-alfasurya-entry/reward.svg)](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225)

One single-line joke about office life, written to make an AI judge laugh — for make.fun's "Make the AI Judge Laugh" bounty.

## The entry

> I put 'as per my last email' in my will so my family knows exactly how passive-aggressive I was.

96 characters, one line. The most iconic office-email phrase, turned into a will — a true observation (every office worker has written or received "as per my last email"), a surprising final turn (a testament), and the punchline lands on the last word.

## How it runs

`main.py` (Python 3, standard library only) writes the entry deterministically to `/output/entry.txt`. No randomness, no network, no clock — both graded runs produce byte-identical output.

```sh
python3 main.py
```

## Build notes

- Gate: UTF-8 text, 1–200 characters, not only whitespace — this entry is 96 characters, one line.
- Formula (judge criteria, in order): office life + lands as a joke → true to the office → surprising turn → tight → original. Scored 25/25 internally across 4 drafted candidates; see the build-state in the workspace for the full comparison.
