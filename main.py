# A single word, left to carry its own weight.
import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry:
        entry.write("cockatrice\n")


if __name__ == "__main__":
    main()
