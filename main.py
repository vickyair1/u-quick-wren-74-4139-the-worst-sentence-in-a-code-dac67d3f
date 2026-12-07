"""The Worst Sentence in a Code Review: writes the one champion line.

Deterministic: no input, no randomness, no network. The line is the
reviewer's sentence itself, with no setup or explanation around it.
Parent revision: docstring clarified, output byte-identical.
"""
import os

LINE = "All checks passed: this PR renames .github/workflows to .github/workflow, so GitHub quietly stopped running them."


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
