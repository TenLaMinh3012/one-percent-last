"""One percent battery: the phone says goodbye."""

import os

# Dramatic final words, sized for a dying screen.
TO_CHARGER = "Tell my charger I waited."
TO_GROUP_CHAT = "Tell the group chat I saw everything."
LAST_WARNING = "And whatever you do, do not open the camera app now."
LIMIT = 160


def build_line() -> str:
    beats = [TO_CHARGER, TO_GROUP_CHAT, LAST_WARNING]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) < LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    farewell = build_line()
    check(farewell)
    emit(farewell)
