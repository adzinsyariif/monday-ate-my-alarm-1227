import os

LINE = (
    "Sorry I'm late: my alarm went off in my dream, dream-me hit snooze "
    "and got promoted, and real-me is locked out in mismatched socks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
