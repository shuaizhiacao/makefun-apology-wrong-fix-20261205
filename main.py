"""Write the apology-after-the-wrong-fix entry and check its length."""

from pathlib import Path

ENTRY = (
    "Sorry — I patched the symptom, closed the ticket, "
    "then the root cause filed a bug about me. Severity: me."
)

OUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry is whitespace-only"
    assert 1 <= len(text) <= 220, f"entry length {len(text)} outside 1-220"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text + "\n", encoding="utf-8")
    Path("entry.txt").write_text(text + "\n", encoding="utf-8")
    print(len(text))
    print(text)


if __name__ == "__main__":
    main()
