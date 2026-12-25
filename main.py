"""Last words of a phone at one percent battery."""

import os

TEXT = (
    "Tell my charger I waited. Tell the group chat I saw everything. "
    "And whatever you do, do not open the camera app now."
)


def main() -> None:
    assert 1 <= len(TEXT) < 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
