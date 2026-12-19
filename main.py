"""Last cookie excuse entry."""

from pathlib import Path

ENTRY = (
    "I guarded the last Christmas cookie so closely that the safest "
    "place became inside the guard."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 120 or "\n" in entry:
        raise ValueError("Cookie excuse must be one line of at most 120 characters")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
