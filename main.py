"""Sell Sunscreen to a Vampire.

The line works by building a rhythm and then breaking it with bathos.
Three short sentences stack up everything that has failed to kill the
vampire — stakes, silver, six centuries of hunters — each one grander
and more dramatic than the last. Then the twist: the thing that might
finally do it is not dramatic at all, but an ordinary Tuesday in July.
That is the joke, and it is also the sales pitch: the sun is the one
killer his immortality has no answer for, and SPF 50 is the answer.
The closer lands the absurdity — for a vampire, a sunburn is not a
sunburn, it is the end of eternity — so buying the bottle is not
vanity, it is survival. Funny, because eternity is threatened by a
weekday; convincing, because the product is the only thing standing
between him and that ending; original, because it reaches for the
calendar, not the coffin, the mirror or the garlic.
"""

import os

ENTRY = (
    "Stakes couldn't kill you. Silver couldn't kill you. "
    "Six centuries of hunters couldn't kill you. "
    "Don't let a Tuesday in July do it — "
    "SPF 50, because eternity shouldn't end in a sunburn."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Gate checks: the entry must be a single line of 1-199 characters.
    assert 1 <= len(ENTRY) <= 199, f"length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"

    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written file does not match ENTRY"
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
