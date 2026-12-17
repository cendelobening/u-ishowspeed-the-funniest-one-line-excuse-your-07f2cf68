# The Umbrella Eloped

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/cendelobening/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/cendelobening/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

A one-line excuse, told by the umbrella itself, for vanishing in the rain.
The program writes the single line (at most 280 characters) to
`entry.txt` inside `$OUTPUT_DIR` (falling back to `./output/entry.txt`)
with world-readable `0644` permissions, and prints it to stdout.

## Run

```sh
python3 main.py
# or choose the output directory:
OUTPUT_DIR=/output python3 main.py
```

Pure Python standard library; no dependencies.
