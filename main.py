#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to entry.txt.

The formula is a paste-ready prompt a developer hands to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass. It sets
the agent's role, names concrete engineering constraints, forces a
verification loop with proof, and stays reusable across projects through
placeholders and short variants.
"""

import os

FORMULA = """FORMULA: You are a staff TypeScript engineer building [APP] for [USER] in one pass.
1. TYPES: strict mode; `any`, `as`, `@ts-ignore`, `!` banned — every value has an explicit type; unknown inputs are validated at the boundary and narrowed, never cast.
2. ERRORS: every failure is a typed error with a message; no silent defaults, no swallowed exceptions.
3. TESTS: one test per public function — happy path + one failure path.
4. GATE (non-negotiable): `npm run build && npm run lint && npm test` exit 0, zero warnings.
5. PROOF: run the app end-to-end on real input; list each requirement with the test/command proving it and paste the passing output. Fix failures, re-run the full gate — never loosen it.
VARIANTS: CLI → `--help` + exit codes; web → one smoke test per route; library → test the exported API only."""


def main() -> None:
    # Self-check against the competition gate: 1-1000 UTF-8 chars, not blank.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    assert FORMULA.strip(), "formula must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {path}")


if __name__ == "__main__":
    main()
