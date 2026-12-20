"""Out-of-office auto-reply entry: one line, delivered with a straight face."""

import os
from pathlib import Path

# The deputy is a houseplant. The houseplant has also booked leave.
AUTO_REPLY = (
    "I'm out of office until Monday; urgent emails are auto-forwarded to my "
    "deputy, a houseplant, who has also set an out-of-office reply."
)


def sanity_check(line: str) -> str:
    # One line only, comfortably inside the 200-character gate.
    assert "\n" not in line
    assert 1 <= len(line) <= 200
    return line


def deliver() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(sanity_check(AUTO_REPLY) + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    deliver()
