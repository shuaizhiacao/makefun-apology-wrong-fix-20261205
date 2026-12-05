"""Write one apology line to the absolute grader path only."""

import os
from pathlib import Path

ENTRY = (
    "Sorry — patched the symptom, closed the ticket; "
    "the root cause filed a bug about me. Severity: me."
)

# Default stays /output. MAKEFUN_OUTPUT_DIR is for local tests only.
GRADER_ENTRY = Path("/output/entry.txt")


def entry_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return GRADER_ENTRY


def main() -> None:
    text = ENTRY.strip()
    n = len(text)  # self-check: 1–220 required, aim ≤140
    if not text or text.isspace():
        raise SystemExit("entry is whitespace-only")
    if not 1 <= n <= 220:
        raise SystemExit(f"entry length {n} outside 1-220")
    if n > 140:
        raise SystemExit(f"entry length {n} exceeds punch target 140")
    out = entry_path()
    if not out.is_absolute():
        raise SystemExit(f"refusing relative entry path: {out}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(len(text))
    print(text)


if __name__ == "__main__":
    main()
