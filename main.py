"""Write one funny text message from a dog to its owner."""

from pathlib import Path

ENTRY = (
    "hey, i buried your left shoe in an undisclosed location (the yard) "
    "for safekeeping. i have since lost the location. "
    "guarding the right shoe with my life."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
