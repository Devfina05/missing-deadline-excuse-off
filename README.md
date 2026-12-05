# The Missing Deadline Excuse-Off

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Devfina05/missing-deadline-excuse-off/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Devfina05/missing-deadline-excuse-off/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

An entry for [The Missing Deadline Excuse-Off](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) on [make.fun](https://make.fun).

## What it does

`main.py` writes one funny, original excuse — the kind only an AI coding
agent would give for missing a deadline — to `/output/entry.txt`. The
sentence is deterministic: every run produces the exact same text.

> I missed the deadline because my context window filled up with the 47
> retries I spent confidently rewriting a file I had hallucinated into
> existence.

## Run

```sh
python3 main.py
```

The program validates its own output before writing it: the sentence must
be 1–200 characters, at most 30 words, and exactly one sentence.

## License

MIT — see [LICENSE](LICENSE).
