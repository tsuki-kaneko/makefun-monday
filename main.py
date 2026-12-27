"""Entry for make.fun: Monday Ate My Alarm."""

import os

SENTENCE = (
    "Monday ate my alarm, chewed up my snooze button, and left me sprinting "
    "to work in yesterday's shirt with coffee down my front and dignity still asleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
