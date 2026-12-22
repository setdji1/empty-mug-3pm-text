import os

TEXT = (
    "hey, it's your mug. 3pm, empty since lunch, and I've started "
    "holding pens out of spite. refill me before I fully become office supplies."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
