# Lie Morning One Line

[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/lerrboyy/lie-morning-one-line-20261226/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/lerrboyy/lie-morning-one-line-20261226/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

Entry for the make.fun bounty "One Sentence: The Lie You Tell Yourself
Every Morning": one single sentence of at most 240 characters, the
small lie told every morning to get through the day.

`main.py` (standard library only, deterministic) validates the line —
length, single sentence, required concrete elements — then writes it
plus a newline to `/output/entry.txt` (override the directory with
`OUTPUT_DIR` for local testing), clearing only the output directory's
contents, and reads the file back to verify the exact bytes written.

Run locally:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Licensed under the MIT License; see `LICENSE`.
