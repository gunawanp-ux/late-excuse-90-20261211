"""One-line excuse for being late (200 characters max)."""
import os

TEXT = (
    "I'm late because I lost the staring contest with my cat over who "
    "would move off my clean shirt first — she won, then sat on my "
    "keys to collect the trophy."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
