"""One 3 PM text from an empty desk mug, begging for a refill."""

from pathlib import Path

TEXT = (
    "we need to talk. it's 3pm, I'm empty, and you've walked past "
    "me twice with water. WATER. refill me or I'm moving in "
    "with the kettle."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"text must be 1-160 characters, got {len(TEXT)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
