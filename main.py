"""Tiny holiday entry for make.fun.

Today deserves a holiday so small it fits between
breakfast and ignoring every notification with intent.
The inbox becomes decor, the door becomes the plan.
"""

import os

HOLIDAY = "National Pretend The Inbox Is Decorative Day"
LINE = (
    "Today is National Pretend The Inbox Is Decorative Day: "
    "we admire it, we do not open it, we go outside."
)
LIMIT = 140


def todays_holiday():
    """Name the tiny holiday and its one sacred rule."""
    return LINE


def one_breath(text):
    """Keep the proclamation on a single breath."""
    return " ".join(text.split())


def proclaim(line):
    """Check the holiday fits its tiny official scroll."""
    cleaned = one_breath(line)
    if HOLIDAY not in cleaned:
        raise ValueError("a holiday needs its ridiculous name")
    if len(cleaned) > LIMIT:
        raise ValueError("tiny holidays respect tiny limits")
    if cleaned.count(".") < 1:
        raise ValueError("even tiny holidays end somewhere")
    return cleaned


def scroll_folder():
    """Where the finished proclamation is delivered."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def post_notice(line):
    """Pin the holiday notice where the harness looks."""
    path = os.path.join(scroll_folder(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def confetti_count(line):
    """Official confetti allowance, counted in characters."""
    return len(line)


def main():
    line = proclaim(todays_holiday())
    assert confetti_count(line) == 102
    post_notice(line)
    print(line)


if __name__ == "__main__":
    main()
