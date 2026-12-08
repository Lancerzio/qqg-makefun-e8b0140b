from pathlib import Path

INSTRUCTION = (
    "Run the regression test by name and verify its PASS in the runner output; "
    "if no tests ran, report the fix as unverified."
)


def main() -> None:
    entry_file = Path("/output") / "entry.txt"
    entry_file.write_text(INSTRUCTION, encoding="utf-8")


if __name__ == "__main__":
    main()
