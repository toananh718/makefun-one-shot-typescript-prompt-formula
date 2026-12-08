"""One-shot TypeScript prompt formula.

A reusable prompt you can paste into any coding agent to get a complete
TypeScript app in one pass: strict mode, no any, explicit types
everywhere, Result-style errors, schema-validated input, tests first,
and a green build before it stops.

Writes the formula to /output/entry.txt for the make.fun bounty. The
bounty gate takes 1-1000 characters, so the formula is validated before
it is written: ASCII only, one line, inside the gate.
"""

from pathlib import Path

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

MAX_CHARS = 1000
OUT_FILE = Path("/output/entry.txt")


def check_formula(text: str) -> None:
    """Refuse a formula the bounty gate would reject."""
    if not text or text.strip() != text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")


def save_formula(text: str) -> Path:
    """Validate the formula, write it to the output file, return the path."""
    check_formula(text)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    return OUT_FILE


def main() -> None:
    save_formula(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
