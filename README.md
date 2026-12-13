# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Banudwi/game-character-yelp-line/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Banudwi/game-character-yelp-line/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp review written by a game character about the player who
controls them: a one-star rating, one concrete bad habit, and a sting.

> ★☆☆☆☆ Left me AFK in a boss fight for 23 minutes; our healer wrote my will, the tank held my funeral, and he came back asking why we wiped.

## How it works

`main.py` (harness `program/v1`) validates the entry first — it must be
1-199 characters and a single line, otherwise it raises `ValueError` —
then writes the entry above — 139 characters, one line, UTF-8 — to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`,
and prints it to stdout. Run it with:

```sh
python3 main.py
```
