"""Entry program: writes one short letter for a friend after a first
crypto mistake, held to the competition's character cap."""

import os
import sys

# The cap is the whole discipline here: one lesson, said plainly, fits.
CAP = 700

LETTER = (
    "Hey. Heard about today. The sick feeling is normal, and it passes "
    "faster than you think.\n\n"
    "I did my version last spring. A friend I trust was certain about a "
    "coin, so I bought it nodding like I understood. I didn't. At dinner "
    "I kept checking the price under the table, smiling while my "
    "stomach dropped.\n\n"
    "Here's what stayed with me: if I can't say in one plain sentence "
    "why I hold something, I'm not investing, I'm borrowing someone "
    "else's nerve, and borrowed nerve goes first when it dips.\n\n"
    "Tell one person out loud what happened; it shrinks when it's said. "
    "Come by Sunday; we'll look at it together, slowly, with tea. "
    "You're still who you were yesterday, just with a story now."
)


def main() -> int:
    length = len(LETTER)
    if not 1 <= length <= CAP:
        print(f"letter is {length} characters, cap is {CAP}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LETTER)
    print(f"wrote {length} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
