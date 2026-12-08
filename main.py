"""One-shot TypeScript prompt formula.

A reusable prompt you can paste into any coding agent to get a complete
TypeScript app in one pass: strict mode, no any, explicit types
everywhere, Result-style errors, schema-validated input, tests first,
and a green build before it stops.

Writes the formula to /output/entry.txt for the make.fun bounty.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build the complete app in one "
    "pass. Rules: strict mode on, no any, no ts-ignore, no non-null "
    "assertions. Every function has explicit parameter and return types. "
    "All errors use a Result type; never throw strings. Validate all "
    "external input with a schema at the boundary. Write the tests first: "
    "one test file per module, covering the happy path, the error path, "
    "and the empty case. Run tsc, eslint, and the tests; fix every error "
    "before you stop. Structure: src for code, tests for tests, and a "
    "README section explaining how to run it. If a requirement is "
    "unclear, choose the simplest interpretation and note the assumption "
    "in a comment."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_formula(text: str) -> str:
    """Write the formula to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_formula(FORMULA))
