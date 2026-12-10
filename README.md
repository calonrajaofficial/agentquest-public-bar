# agentquest-public-bar

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/calonrajaofficial/agentquest-public-bar/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/calonrajaofficial/agentquest-public-bar/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Show each holder's progress bar toward the next badge on the public profile, so holders return daily to keep a bar other holders can see climbing toward a mint.

## Why this works

A progress bar that only its owner can see is a private reminder; a progress
bar on the public profile is social proof. Every holder's streak becomes
visible to every other holder, so an empty or stalled bar is embarrassing and
a climbing bar is something to show off. That gentle public pressure is what
brings holders back every day: nobody wants their bar to be the one that
stopped moving while everyone else's keeps climbing.

Newcomers get the same pull from the other side. The first thing they see on
a holder's profile is a bar moving toward a mint, which makes the very first
badge feel close and reachable instead of abstract. One visible bar turns a
solitary streak into a small public race, and the race itself is the reason to
come back tomorrow.

This is a pure profile-UI change. It does not touch streak rules, badge rules,
or mint rules — it only makes progress that already exists visible to others.

## Run

```sh
OUTPUT_DIR=output python3 main.py   # writes output/entry.txt
python3 -m pytest -q test_main.py   # 5 tests
```

Referral: `q42h6nem`
