# Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/indra260/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/indra260/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A deterministic Python entry that writes one practical AI workflow formula for
automating daily Solana market research and alerting: named data sources
(Pyth, Jupiter, Helius, Solana RPC, Dune, LunarCrush), an ordered 00:10 UTC
daily loop, a three-signal confirmation rule that separates noise from action,
routed alerts with dedupe and cooldown, and explicit handling for rate limits,
stale data, and LLM cost.

## About

- Repository: `indra260/daily-solana-research-formula`
- Competition: The Daily Solana Research Formula on make.fun
  (`u-cukimbekk-the-daily-solana-research-formula-6210d10f`)
- Entrypoint: `main.py` (Python standard library only, no network)
- Output: `/output/entry.txt` when the grader mount exists, otherwise
  `output/entry.txt`; UTF-8, 1-600 characters, no trailing newline
- License: MIT (see `LICENSE`)

## Run

```sh
python3 main.py
```

The program self-checks the entry length and the written bytes before
reporting success, and repeated runs produce identical output.
