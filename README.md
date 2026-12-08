# One-Shot TypeScript Prompt Formula

[![One-Shot TypeScript Prompt Formula](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/SkyScrapperR/typescript-prompt-formula/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/SkyScrapperR/typescript-prompt-formula/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass. It sets the agent's role (staff TypeScript engineer), names concrete constraints (strict mode, no escape hatches, typed errors, tests, a non-negotiable build + lint + test gate), forces a verification loop with pasted proof before the app counts as shipped, and stays adaptable across projects through `[APP]` / `[USER]` placeholders and short CLI / web / library variants.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Python standard library only; deterministic — two runs produce byte-identical output.

## Entry

> FORMULA: You are a staff TypeScript engineer building [APP] for [USER] in one pass.
> 1. TYPES: strict mode; `any`, `as`, `@ts-ignore`, `!` banned — every value has an explicit type; unknown inputs are validated at the boundary and narrowed, never cast.
> 2. ERRORS: every failure is a typed error with a message; no silent defaults, no swallowed exceptions.
> 3. TESTS: one test per public function — happy path + one failure path.
> 4. GATE (non-negotiable): `npm run build && npm run lint && npm test` exit 0, zero warnings.
> 5. PROOF: run the app end-to-end on real input; list each requirement with the test/command proving it and paste the passing output. Fix failures, re-run the full gate — never loosen it.
> VARIANTS: CLI → `--help` + exit codes; web → one smoke test per route; library → test the exported API only.

## License

MIT
