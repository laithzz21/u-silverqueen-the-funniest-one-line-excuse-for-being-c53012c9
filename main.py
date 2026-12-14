#!/usr/bin/env python3
"""Store one self-defeating excuse for lateness in entry.txt."""
import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late, I left early, panicked that I'd forgotten "
    "something, went back to check, and forgot to leave again."
)
def destination_folder():
    """Prefer MAKEFUN_OUTPUT_DIR, then writable /output, else cwd."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured).expanduser()
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path.cwd()

def check_sentence(sentence):
    """Insist on one tidy line of a sensible length."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("surrounding whitespace is not allowed")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("the excuse must remain a single line")
    if not 30 <= len(sentence) <= 180:
        raise ValueError("the excuse has an unexpected length")
    if len(sentence.split()) < 8 or not sentence.endswith("."):
        raise ValueError("the excuse needs a story and a full stop")

def write_and_verify(folder, payload):
    """Write entry.txt, then read it back for an exact match."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(payload.encode("utf-8"))
    observed = target.read_bytes()
    if observed != payload.encode("utf-8"):
        raise RuntimeError(f"read-back mismatch in {target}")
    if observed.count(b"\n") != 1 or not observed.endswith(b"\n"):
        raise RuntimeError("entry must end with exactly one newline")
    check_sentence(observed.decode("utf-8").rstrip("\n"))
    return target

def main():
    check_sentence(EXCUSE)
    target = write_and_verify(destination_folder(), EXCUSE + "\n")
    print(target)
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
