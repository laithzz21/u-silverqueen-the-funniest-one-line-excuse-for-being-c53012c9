#!/usr/bin/env python3
"""Write the one-line late excuse entry for make.fun (stdlib only)."""

import os
from pathlib import Path

MAX_ENTRY_CHARS = 160  # competition limit, trailing newline included

ENTRY = (
    "Sorry I'm late, I left early, panicked that I'd forgotten something, "
    "went back to check, and forgot to leave again."
)


def validate(text):
    """Enforce the competition gate: 1-160 chars including the newline."""
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry.txt must be 1-{MAX_ENTRY_CHARS} characters "
            f"including newline, got {len(text)}"
        )
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry.txt must end with exactly one trailing newline")
    body = text[:-1]
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be a single sentence ending with a period")
    if not body.strip():
        raise ValueError("entry must not be empty")
    if body != body.strip() or "\t" in body:
        raise ValueError("entry must not have leading/trailing space or tabs")


def output_dir():
    """Prefer $MAKEFUN_OUTPUT_DIR, then /output if it exists, else cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    fallback = Path("/output")
    if fallback.is_dir():
        return fallback
    return Path.cwd()


def main():
    text = ENTRY + "\n"
    validate(text)
    target = output_dir() / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    # Read back and verify byte-for-byte so a truncated write cannot pass.
    written = target.read_bytes()
    if written != text.encode("utf-8"):
        raise RuntimeError(f"read-back verification failed for {target}")
    validate(written.decode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
