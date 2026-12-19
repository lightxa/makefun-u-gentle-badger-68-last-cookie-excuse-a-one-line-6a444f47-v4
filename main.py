"""Write the one line entry to the output file."""

from pathlib import Path

ENTRY = (
    "I guarded the last Christmas cookie so closely that "
    "the safest place became inside the guard."
)
EXPECTED_LENGTH = 93


def main() -> None:
    if len(ENTRY) != EXPECTED_LENGTH:
        raise ValueError(
            f"Entry length {len(ENTRY)} does not match {EXPECTED_LENGTH}"
        )
    if len(ENTRY) > 120:
        raise ValueError("Entry exceeds 120 characters")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("Entry must be a single non empty line")

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
