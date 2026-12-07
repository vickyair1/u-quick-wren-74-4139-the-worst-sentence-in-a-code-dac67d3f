"""The Worst Sentence in a Code Review — entrypoint.

Writes the single champion sentence to /output/entry.txt. Fully
deterministic: no input, no randomness, no network. The sentence
stands alone, exactly as a reviewer would say it.
"""
import os

LINE = "All checks passed: this PR renames .github/workflows to .github/workflow, so GitHub quietly stopped running them."


def write_entry(path: str) -> None:
    """Write the champion line plus a trailing newline to `path`."""
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    write_entry(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


if __name__ == "__main__":
    main()
