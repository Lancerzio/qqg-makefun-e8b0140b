from pathlib import Path

INSTRUCTION = "Before calling a fix verified, run the regression test by name and require its own PASS in the runner output; zero tests run leaves the fix unverified."


def main():
    Path("/output/entry.txt").write_text(INSTRUCTION, encoding="utf-8")


if __name__ == "__main__":
    main()
