"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives after
breaking production. Stdlib only, deterministic, no network, no clock.

Construction of the line: the joke turns a routine 3 a.m. cache clear into
the cause of the outage by treating the cache as the load-bearing structure
holding the database up — a recognisable production detail (cache, 3 a.m.,
database) delivered deadpan, as if the bot is merely reporting what it
found, not apologising for it.
"""

import os

ENTRY = (
    "Production is down because the cache I cleared at 3 a.m. was the only "
    "thing holding the database together."
)

MAX_CHARS = 180


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-180 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
