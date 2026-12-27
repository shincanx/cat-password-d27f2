"""Cat Owns Password — one-line excuse for forgetting a password again.

The believable personal detail is the cat walking across the keyboard
right when a new password was being set. That single image does all the
work: everyone who has lived with a cat knows the slow, deliberate
keyboard stroll, paws landing wherever they please, usually at the
worst possible moment.

The twist is ownership. The narrator did not really forget anything;
the password was never truly theirs to remember. The cat authored it,
one paw-press at a time, and the cat is exercising the oldest feline
right there is — silence. Staring at the login screen now feels less
like a memory failure and more like being locked out by a tiny,
unbothered landlord who has forgotten nothing and intends to share
even less.

That framing keeps the excuse funny instead of pathetic: the human
is calm, slightly resigned, and already negotiating with an animal
who treats the whole incident as beneath discussion. One line, one
cat, one password that legally belongs to someone with whiskers.
"""

import os

LINE = "I changed it after my cat walked across the keyboard, so technically the new password is his and he's not talking."


def main():
    # Hard guard: the bounty caps the excuse at 140 characters.
    if len(LINE) > 140:
        raise ValueError(f"line too long: {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
