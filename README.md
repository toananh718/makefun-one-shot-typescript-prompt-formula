# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/toananh718/makefun-one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/toananh718/makefun-one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

## The formula

A reusable prompt for building a complete TypeScript app in one pass: strict mode on, no `any`, no `ts-ignore`, no non-null assertions. Every function has explicit parameter and return types, all errors use a Result type, and every external input is validated with a schema at the boundary. Tests come first — one file per module, covering the happy path, the error path, and the empty case — and `tsc`, `eslint`, and the tests all run green before it stops. Unclear requirements get the simplest interpretation, noted in a comment.

## How it works

`main.py` holds the formula as a single string and writes it to `/output/entry.txt`, then prints it to the console. No dependencies, no network calls, just the standard library.

## Run it

```sh
python3 main.py
```

The entry lands in `/output/entry.txt` (674 characters, within the 1–1000 gate).

---

<sub>Entered on [make.fun](https://make.fun/?ref=yjzjyctk&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
