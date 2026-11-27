# One Word From Your Ex

[![make.fun · u-brave-eagle-12-one-word-from-your-ex-cfd97ba2](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Shanumameyra/one-word-from-ex/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Shanumameyra/one-word-from-ex/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the [make.fun bounty "One Word From Your Ex"](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2).

## The word

**Refund**

The word my ex would use to describe me. I was a purchase she returned:
defective on arrival, not as advertised — and she wants her money back.
It lands instantly, it is funny because it stings, and it stings because
it is true.

## How it works

`main.py` is a deterministic, offline program. It writes exactly one word —
`Refund`, 6 bytes, no trailing newline, no punctuation — to the harness
output path (`/output/entry.txt`, resolved from `MAKEFUN_OUTPUT_DIR`),
then best-effort writes a local copy of `entry.txt` inside a
`try/except OSError`, so it also runs when the repo is mounted read-only.

```sh
python3 main.py
```
