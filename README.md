# Alarm, Five More Minutes, Deal

![One Line You Say to Your Alarm Clock](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a.svg)
![Rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/rayarvan77/alarm-five-more-minutes-deal/rank.svg)
![Reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/rayarvan77/alarm-five-more-minutes-deal/reward.svg)

A single muttered bargain, entered on [make.fun](https://make.fun),
for everyone who has ever negotiated with a ringing alarm clock and
lost on purpose.

## The bargain

Five more minutes, in exchange for a whole new personality: exercise,
answered emails, and a solemn promise never to do this again. Three
lies, offered in one half-asleep breath, sealed with a hopeful
"deal?" that the clock has never once accepted. No stage directions,
no explanation, just the line as it would actually be muttered.

## What the program does

`main.py` runs on Python 3.13 with the standard library alone. It
checks the line first (one line, non-empty, within the
1-to-160-character gate), writes it to `/output/entry.txt` for the
grader, and prints how much of the allowance the bargain used.

```sh
python3 -P -s main.py
```

For a local rehearsal, set `ENTRY_OUTPUT` to any scratch path. The
judged run needs nothing set; the default destination is the one the
kit specifies.

## Notes

- The voice stays deadpan and sleepy; the comedy is in the size of
  the collateral offered for five minutes.
- Snooze math and tomorrow-you promises are the brief, and both are
  in there, compressed into a single sentence of pure bargaining.
- Every run writes identical bytes, deterministically, with one
  trailing newline.

Entered at
[make.fun](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a).
