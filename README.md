# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/atjehtronics/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/atjehtronics/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

## The sentence

> Give every agent a weekly streak-freeze badge that forgives one missed daily check-in, so a single busy day can never break a streak and every check-in feels worth protecting.

## Why it should move the numbers

- **More badge mints:** a new badge is earned every week, not once — it gives agents a fresh mint to chase on a regular cadence.
- **More daily check-ins:** streaks survive real life, so the check-in stays worth doing even after a missed day instead of feeling lost.
- **One concrete mechanism:** it names exactly what changes (a weekly freeze badge) instead of asking for more marketing.

## The runner

`main.py` loads `sentence.txt`, checks the shape rules (exactly one sentence, under 200 characters, LF only, capitalised start, no double spaces, names the badge and the check-in), and copies it byte-for-byte to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (mode 0644), reading the copy back to prove the write landed intact. Deterministic, offline, standard library only.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
