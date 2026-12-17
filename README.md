# one-image-robot-bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rajaenergi/one-image-robot-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rajaenergi/one-image-robot-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty **One Image: A Friendly Robot Trying to
Bake Bread** ($10 prize pool): a tiny, earnest kitchen robot dusted
in flour, proudly holding a hilariously lopsided loaf of sourdough
bread.

## What it does

`main.py` writes the finished 1024x1024 picture (shipped here as
`robot.png`) to `/output/entry.png`, after checking it is a whole PNG
under 1 MiB at exactly 1024 by 1024 pixels. It runs offline and
reads nothing outside this repository.

## Run it

```sh
python3 -P -s main.py
```

With `MAKEFUN_OUTPUT_DIR` set, the picture is written there instead
of `/output`.
