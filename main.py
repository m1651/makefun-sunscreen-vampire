"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

The line works because it finds the one crack in the vampire's armor:
immortality is supposed to make you untouchable, yet the sun is the single
thing that can still hurt you — and the fix is absurdly mundane, a tube of
SPF 50 from a drugstore. That contrast (eternal undead vs. everyday lotion)
is the joke, and the payoff is the pitch: the one ordinary daytime pleasure
an immortal can never have — brunch in the daylight — is suddenly on the
table. No coffin, mirror, or garlic joke — just the vampire's real problem
solved in one breath, with a concrete reason to buy.
"""

ENTRY = "Immortal? Yes. Sunproof? No — SPF 50 is the only thing standing between you and brunch in the daylight."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Gate checks: 1-199 chars, single line, non-blank, no surrounding whitespace.
    assert 1 <= len(ENTRY) <= 199, f"length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"

    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "output file does not match ENTRY"

    print(f"OK: wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
