"""The Song on Repeat in Your Headphones the Longest.

Some songs you play; this one moved in, changed the locks,
and shows up at 2 a.m. uninvited.
"""

from pathlib import Path

ENTRY = (
    "'Mr. Brightside' has lived rent-free in my headphones since "
    "2004 — I don't choose it anymore; it chooses me at 2 a.m."
)
MAX_CHARS = 160


def check(entry: str) -> None:
    """One line, on repeat since 2004.

    The year and the 2 a.m. detail are what make the loop feel
    lived-in rather than generic, so keep both pinned down.
    """
    for detail in ("2004", "2 a.m."):
        if detail not in entry:
            raise ValueError(f"missing repeat detail: {detail}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("one clean line only")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry out of range")


def main() -> None:
    check(ENTRY)
    for target in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
