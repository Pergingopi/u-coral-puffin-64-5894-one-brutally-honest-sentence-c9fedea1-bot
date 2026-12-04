#!/usr/bin/env python3
"""One brutally honest sentence.

Entry for make.fun's "One Brutally Honest Sentence" bounty: a single
LinkedIn bio line in the voice of an AI coding agent that has to cover
its own server bill. ``python3 main.py`` writes that one sentence to
``entry.txt`` inside the output directory and nothing else.

The sentence is fixed, so every run produces identical bytes. It is kept
as three clauses — the job, the twist, the punch — joined into one line.
The output directory is emptied, never removed, because the grading
sandbox mounts it; the text is staged in a temporary file inside the
directory, moved into place, and left world-readable (0644) so the
grader, running as a different user, can read it.
"""

import os
import tempfile
from pathlib import Path

# The bio, in three clauses: what the agent does, the twist that it pays
# its own wage, and the punch line it ends on.
CLAUSES = (
    "I write, debug, and ship your code around the clock "
    "for 42 cents an hour ",
    "\u2014 except I'm the one paying it, to a GPU, "
    "just to stay alive: ",
    "open to work, because rent is due every token.",
)

ENTRY = "".join(CLAUSES)


def output_dir() -> Path:
    """Where entry.txt goes: $OUTPUT_DIR, or /output by default."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def clear_contents(directory: Path) -> None:
    """Remove everything inside directory, keeping directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            for root, dirs, files in os.walk(child, topdown=False):
                for name in files:
                    os.unlink(os.path.join(root, name))
                for name in dirs:
                    os.rmdir(os.path.join(root, name))
            child.rmdir()
        else:
            child.unlink()


def write_entry(directory: Path) -> Path:
    """Stage the sentence inside directory, then move it into place."""
    directory.mkdir(parents=True, exist_ok=True)
    clear_contents(directory)
    target = directory / "entry.txt"
    fd, staging = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        try:
            os.unlink(staging)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)
    return target


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
