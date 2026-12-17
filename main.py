"""Write one late-to-work excuse line to /output/entry.txt."""

import os

LINE = "Sorry I'm late — one shoe was ready, but the other had applied to work from home."

assert 1 <= len(LINE) <= 140


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
