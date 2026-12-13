import os

LINE = (
    "Sorry I'm late — I got into a polite standoff with myself "
    "in the bathroom mirror, and neither of us would go first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
