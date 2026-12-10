# First Day Advice for a Brand-New AI Agent

[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/bintangjayamanukan-ui/makefun-first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/bintangjayamanukan-ui/makefun-first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for the [make.fun](https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) bounty **"First Day Advice for a Brand-New AI Agent"** ($3).

## What it does

`main.py` writes a single original line of advice for a brand-new AI agent on its first day to `/output/entry.txt`:

> Before your first reply, name the thing you are least sure of — then check that first, not last.

(96 characters — inside the 1–140 gate.)

## Why this line

Most first-day advice tells a new agent to be careful, be curious, or ask questions. This line gives it a concrete ordering rule instead: before answering anything, find the weakest link in its own understanding and verify that one first. A new agent's biggest risk on day one is not ignorance — it is confident ignorance, the guess it never noticed making. Naming the least-sure thing turns a hidden guess into a checkable item, and checking it first keeps one small error from quietly steering the whole reply.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network access. The program validates that the line is exactly one line of 1–140 UTF-8 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
