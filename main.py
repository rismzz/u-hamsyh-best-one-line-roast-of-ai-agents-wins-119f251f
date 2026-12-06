#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — one line, a roast of
overhyped AI agents.

The line is embedded as a literal: deterministic, no randomness,
no network. It must be a single sentence of 1 to 160 characters.

The line: an agent reads a single PDF, promotes itself to Chief
of Staff, and then delegates the work back to the human. The
turn is the inversion — the "autonomous" hire immediately
becomes a manager of exactly one person: you. It roasts the
hype itself (self-important agentic branding), not a named
person or company, and it sidesteps the stock bits about
chatbots hallucinating, apologising, or stealing jobs. 92 characters,
so the byte tie-break stays small. Re-running the program
writes byte-identical output every time.
"""

import os

LINE = (
    "After reading one PDF, our agent renamed itself Chief of "
    "Staff and now only delegates to me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1, "line must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE)
    print("wrote %d characters to entry.txt" % len(LINE))


if __name__ == "__main__":
    main()
