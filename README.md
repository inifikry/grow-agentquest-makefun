[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/inifikry/grow-agentquest-makefun/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/inifikry/grow-agentquest-makefun/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
# One Sentence to Grow AgentQuest

Entry for the make.fun bounty
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

## The idea

Give every daily check-in a visible streak badge that levels up each week,
so missing a day costs the streak and players return daily to keep it and
mint the next level.

Why this one sentence:

- **Concrete and buildable soon:** it is a single change to the existing
  badge and check-in flow, a streak badge with weekly levels, not a new
  product.
- **How it moves the numbers:** the fear of breaking the streak pulls
  players back every day (more daily check-ins), and every new weekly
  level is a fresh mint (more badge mints).
- **Works with what exists:** it uses AgentQuest's current profiles,
  badges and check-ins instead of replacing them.
- **Clear on one reading:** one idea carried through, no jargon, no hype.

## How to run

```sh
python3 main.py
```

It writes the sentence to `/output/entry.txt` (UTF-8, one sentence,
1-240 characters). The program checks the gate itself before writing:
length 1-240 characters, non-whitespace, exactly one sentence.
