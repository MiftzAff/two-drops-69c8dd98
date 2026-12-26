"""One line: a passive-aggressive note for the shared coffee machine."""

from pathlib import Path

LINE = (
    "Thanks for the two drops — just enough to prove you were here, "
    "not enough to be forgiven. Brew the next pot, hero."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
