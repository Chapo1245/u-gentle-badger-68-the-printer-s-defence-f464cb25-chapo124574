import os

LINE = (
    "In my defence, you ignored my blinking light for six months. "
    "This jam isn't a malfunction \u2014 it's my performance review."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
