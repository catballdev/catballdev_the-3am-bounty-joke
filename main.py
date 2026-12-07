"""Deterministic entry writer for "The 3AM Bounty Joke" make.fun competition."""

import os
from pathlib import Path


def get_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output if MAKEFUN_OUTPUT_DIR is unset or blank.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt beside this script to entry.txt in the output directory."""
    # Anchor line.txt to main.py's directory so the working directory never matters.
    source_path = Path(__file__).resolve().parent / "line.txt"
    content = source_path.read_bytes()

    output_dir = get_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    output_file.write_bytes(content)
    # Ensure the written artifact is world-readable for the grader.
    output_file.chmod(0o644)


if __name__ == "__main__":
    main()
