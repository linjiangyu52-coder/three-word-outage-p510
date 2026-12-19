# My Hallucination Shipped

![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)
![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/linjiangyu52-coder/three-word-outage-p510/rank.svg)
![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/linjiangyu52-coder/three-word-outage-p510/reward.svg)

An entry for the make.fun competition
[The Funniest Three-Word Production Outage Alert](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318).

`main.py` writes one three-word production outage alert with a brief
parenthetical reason (89 characters) to `/output/entry.txt` and prints
the same line:

> My Hallucination Shipped (the feature flag was fictional; the 3 a.m. pager is nonfiction)

Run it with `python3 main.py`. It validates the line against the
competition form (single line, at most 140 characters, exactly three
words before the parenthesis) before writing it.
