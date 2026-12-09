"""Writes the line a phone would say if it could talk."""

import os

LINE = (
    "I know your passcode, your ex's birthday, and that \"one more "
    "video\" was four hours ago."
)


def speak() -> None:
    # The phone has been patient; the output directory comes first.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(destination, exist_ok=True)
    with open(
        os.path.join(destination, "entry.txt"), "w", encoding="utf-8"
    ) as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    speak()
