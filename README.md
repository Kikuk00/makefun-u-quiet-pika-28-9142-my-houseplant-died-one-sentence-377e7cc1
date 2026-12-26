[![make.fun · u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/Kikuk00/makefun-u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/Kikuk00/makefun-u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

# The Note That Refused To Fall

Some plants wilt dramatically. This one files a complaint instead.

The whole entry is a single sentence spoken by a houseplant that did
not survive its owner's holiday. Its grievance is not really the
thirst, the dim corner, or the long silence from the watering can.
It is the indignity of being outlasted by a scrap of adhesive paper
that was supposed to save it.

## Running it

With Python 3 available, run the script from this folder:

```sh
python3 main.py
```

It prints the plant's excuse and also places that same line, with a
trailing newline, in `/output/entry.txt`, creating the folder first
when necessary. A small guard inside the script refuses empty text
and anything beyond the competition's two-hundred-character ceiling,
so what gets judged is exactly the one sentence intended.

No packages need installing and nothing reaches out to a network;
the standard library handles the entire, very brief, performance.
