"""Write the gift tag entry to /output/entry.txt."""

from pathlib import Path

TAG = (
    "To: Baby Jesus. From: Wise Man #3. Gold, frankincense, myrrh — "
    "and me, panicking: $25 gift card, no receipt."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TAG, encoding="utf-8")


if __name__ == "__main__":
    main()
