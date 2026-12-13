# Funniest One-Line Review of Being Human Wins — make.fun entry

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/Bradestudio/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/Bradestudio/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

## The entry (one sentence, 18 words)

> Being human: five senses, no mute button for 3am thoughts, and knees that sound like bubble wrap. ★★☆☆☆

## Why it works

It opens like a spec sheet — "five senses" is the feature list —
then files two defect reports every owner recognises: the brain
has no mute button at 3am, and the knees sound like bubble wrap.
Each clause is a fresh, specific angle on everyday human life,
the funniest image is saved for last, and the two stars read as
the verdict on the whole product rather than decoration.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the
line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`),
byte-identical on every run, with no trailing newline. Before
writing it checks the brief and the gate itself: 1–180
characters, one unpadded line, at most 25 words, a single
sentence, closing with the star rating. It runs clean under
`python3 -P -s` in a read-only sandbox.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Bounty facts

- Bounty: [Funniest One-Line Review of Being Human Wins](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b) — sponsor hamsyh
- Prize: **$2, top 10 paid**
- Deadline: **14 Des 2026 06:50 WIB**
- Entry: free, judged pairwise by the house judge

## License

MIT — see [LICENSE](LICENSE).
