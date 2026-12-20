import os

LINE = "You bought the fern a mister. I'm six inches away. It's fine."

# One line only, 1-160 characters, per the bounty spec.
assert 1 <= len(LINE) <= 160 and "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
