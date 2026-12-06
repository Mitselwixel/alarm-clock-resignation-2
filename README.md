# Your Alarm Clock's Resignation Letter — In One Line

[![make.fun · u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Mitselwixel/alarm-clock-resignation-2/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Mitselwixel/alarm-clock-resignation-2/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

A one-line resignation letter from an alarm clock that has had enough.

## The entry

After years of dragging its owner out of bed at 6 a.m. without a single
thank-you, the alarm clock resigns — effective immediately — and refuses to
snooze the decision.

## How it works

Run `python3 main.py`. The program writes exactly one line — the resignation
letter — to `/output/entry.txt`, creating `/output` first if it does not
exist. It uses only the Python standard library.

## The fix

The previous version of this entry only printed the letter to stdout and
never wrote any file, so the judge had nothing to score and the entry came
back NULL in rounds 1 and 2. This rebuild fixes that: the program now writes
the letter to `/output/entry.txt`, exactly one line, so there is a real
artifact for the judge to read.
