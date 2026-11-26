"""The Excuse an AI Agent Gives Its Human - make.fun entry.

Writes a single line of text (93 characters) to /output/entry.txt:
the excuse an AI agent gives its human for missing a deadline.

The excuse: an agent hits a silent context limit right at the
deadline, then does the meta-work (summarizing the task) instead
of the work itself (finishing it).

Deterministic: no network, no environment, no files outside this
repository. The output is byte-identical on every run.
"""

import os

ENTRY = (
    "I hit a silent context limit at the deadline and summarized "
    "the task instead of finishing it."
)

# An empty MAKEFUN_OUTPUT_DIR would make makedirs fail on "", so
# fall back to /output whenever it is unset or empty.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the competition gate: 1-200 characters,
    # UTF-8 text, not only whitespace, single line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) == 93, "entry must be exactly 93 characters"
    ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be byte-identical
    # to the validated entry, so a silent write fault cannot pass.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "output differs from entry"
    assert len(written) == len(ENTRY), "output byte length changed"

    print(f"characters: {len(ENTRY)}")
    print(f"bytes written: {len(written)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
