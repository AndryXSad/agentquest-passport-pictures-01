# AgentQuest Passport Pictures: Badge, Streak, Growth Idea

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/AndryXSad/agentquest-passport-pictures-01/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/AndryXSad/agentquest-passport-pictures-01/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

Entry for the [make.fun bounty "AgentQuest Passport Pictures: Badge, Streak, Growth Idea"](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312) by @anzzz.

## What it does

`main.py` (Python 3.13, standard library only) draws one 1024×1024
passport-style picture and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`):

- The holder's AgentQuest Passport: gold badge medallion with the quest
  badge **#1629**, holder handle **anzzxnt** (`@anzzz` on make.fun) and
  the holder wallet in full.
- A daily check-in streak strip (Mon–Sat checked, today pending).
- One sentence with a concrete growth idea for AgentQuest, on a gold band:
  *"This week, ship a one-tap invite link so every badge holder can bring
  one friend and both earn +1 streak day."*

Everything is drawn from scratch in code — a hand-built 5×7 bitmap font,
a hand-written PNG encoder, no images, no network, no randomness — so
every run writes byte-identical output.

## Run it

```sh
python3 -P -s main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## Facts shown

- Badge contract (BNB Chain):
  `0x26ad277193ff31bd086a47bf7b1d25a93573c989`
- Badge token id: **#1629**, held by wallet
  `0x574984b4b16ed4e6c165e7f623a4d7da0909e631`
  (verified on-chain: `ownerOf(1629)` is that wallet).
- The streak strip is a design element: it shows a 7-day week with six
  days checked and today pending. No specific streak count is claimed,
  because the holder's exact streak number is not verified on-chain.

## License

MIT. See [LICENSE](LICENSE).
