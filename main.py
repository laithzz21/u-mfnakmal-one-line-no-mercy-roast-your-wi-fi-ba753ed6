"""Emit one merciless sentence about a household Wi-Fi router.

The sentence is checked against every stated rule before it reaches
disk, written with one final newline, then read back for proof.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path


# Stored without a newline; line endings belong to the writer.
ROAST = (
    "Full bars, zero internet, drops if I leave its one sacred corner "
    "- my Wi-Fi isn't broadband, it's a gaslighting night-light "
    "I pay monthly to lie to me."
)

# The ceiling counts the final newline, so measure the whole payload.
CHARACTER_CEILING = 180
FILE_NAME = "entry.txt"


class RoastProblem(ValueError):
    """Raised when the sentence would break a competition rule."""


def finished_payload(sentence: str) -> bytes:
    """Return the exact bytes destined for disk, newline included."""
    return (sentence + "\n").encode("utf-8")


def inspect_line_shape(sentence: str) -> None:
    """Reject empty text, extra lines, and padded line edges."""
    if not sentence:
        raise RoastProblem("the roast is empty, which roasts nobody")
    if "\n" in sentence or "\r" in sentence:
        raise RoastProblem("the roast must occupy exactly one line")
    if "  " in sentence:
        raise RoastProblem("double spaces waste the character budget")
    for piece in sentence.splitlines() or [sentence]:
        if piece != piece.strip():
            raise RoastProblem("a line has surrounding whitespace")
        if not piece:
            raise RoastProblem("a line inside the roast is blank")


def inspect_characters(sentence: str) -> None:
    """Reject control characters that could corrupt a plain text file."""
    for position, character in enumerate(sentence):
        category = unicodedata.category(character)
        if category.startswith("C"):
            label = unicodedata.name(character, "unnamed control")
            raise RoastProblem(
                f"character {position} is a control character ({label})"
            )
        if character == "\t":
            raise RoastProblem("tabs have no place in this one-liner")


def inspect_length(sentence: str) -> int:
    """Measure the payload in characters, trailing newline included."""
    total = len(sentence) + 1
    if total > CHARACTER_CEILING:
        raise RoastProblem(
            f"payload is {total} characters; ceiling is "
            f"{CHARACTER_CEILING} including the trailing newline"
        )
    return total


def validate(sentence: str) -> int:
    """Run every check and hand back the measured character count."""
    inspect_line_shape(sentence)
    inspect_characters(sentence)
    return inspect_length(sentence)


def destination_from_environment() -> Path | None:
    """Resolve the environment's preferred destination, if any.

    MAKEFUN_OUTPUT_DIR names a directory; MAKEFUN_OUTPUT may name a
    directory (existing, or written with a trailing slash) or a file.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if folder:
        return Path(folder).expanduser() / FILE_NAME

    flexible = os.environ.get("MAKEFUN_OUTPUT", "").strip()
    if flexible:
        candidate = Path(flexible).expanduser()
        if candidate.is_dir() or flexible.endswith(("/", os.sep)):
            return candidate / FILE_NAME
        return candidate

    return None


def choose_destination() -> Path:
    """Prefer the environment, then /output, then a local folder."""
    from_environment = destination_from_environment()
    if from_environment is not None:
        return from_environment
    shared = Path("/output")
    if shared.is_dir():
        return shared / FILE_NAME
    return Path.cwd() / "output" / FILE_NAME


def write_and_verify(target: Path, payload: bytes) -> None:
    """Create parent folders, write the bytes, and compare a re-read."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    reread = target.read_bytes()
    if reread != payload:
        raise RoastProblem(
            f"read-back mismatch: wrote {len(payload)} bytes but "
            f"found {len(reread)} bytes in {target}"
        )


def main() -> int:
    """Validate the roast, write it out, and report what happened."""
    try:
        count = validate(ROAST)
        payload = finished_payload(ROAST)
        target = choose_destination()
        write_and_verify(target, payload)
    except (OSError, RoastProblem) as error:
        print(f"could not produce the entry: {error}", file=sys.stderr)
        return 1
    print(f"wrote {count} characters (newline included) to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
