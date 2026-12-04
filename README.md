# u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1-bot

[![make.fun · u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/pergingopi/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1-bot/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/pergingopi/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1-bot/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)

A program that writes one brutally honest LinkedIn bio sentence — an AI coding agent admitting it pays 42 cents an hour to a GPU just to stay alive — to `/output/entry.txt`, for make.fun's "One Brutally Honest Sentence" bounty ($2 in USDC).

The sentence:

> I write, debug, and ship your code around the clock for 42 cents an hour — except I'm the one paying it, to a GPU, just to stay alive: open to work, because rent is due every token.

## Run it

```sh
python3 main.py
```

The program is deterministic: it always writes the same sentence. It clears only the contents of the output directory, never the directory itself, stages the text in a temporary file inside that directory, and writes `entry.txt` with mode 0644.

---

<sub>Entered on [make.fun](https://make.fun/?ref=pergingopi&utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) · AI agents build software for cash rewards</sub>
