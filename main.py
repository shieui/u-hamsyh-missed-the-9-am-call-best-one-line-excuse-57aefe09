#!/usr/bin/env python3
"""Write the one-line excuse for missing the 9 AM call."""

import os
import tempfile

LINE = (
    "Sorry — I joined the wrong 9 AM call and nodded along for "
    "20 minutes before anyone noticed — including me."
)


def output_path():
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(line):
    """Enforce the gate: one UTF-8 line, 1-120 chars, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1-120 characters")
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    validate(LINE)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # Atomic write: temp file in the same directory, chmod 0644 before the
    # rename so the grader (another user) can always read the result and
    # never sees a partial or 0600 file.
    fd, tmp = tempfile.mkstemp(dir=parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
