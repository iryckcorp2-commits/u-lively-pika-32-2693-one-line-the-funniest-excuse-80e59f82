"""Excuse Calling in Sick entry for make.fun."""

from pathlib import Path

ENTRY = "Sorry, I can't come in: my body has gone on strike, my bed is the picket line, and my thermometer is negotiating the terms."


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line of 1-160 characters.")
    output_root = Path("/output") if Path("/output").is_dir() else Path("output")
    output_root.mkdir(parents=True, exist_ok=True)
    (output_root / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
