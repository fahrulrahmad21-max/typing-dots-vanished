"""Entry for: Typing Dots, Then Nothing: The One-Liner Contest.

One line (max 140 characters): the funniest thought while watching
someone type and then stop.
"""

SETUP = "Those three dots vanished, so now I'm rehearsing replies"
PAYOFF = "to a message that may have just been 'ok' typed by a cat."

LINE = " ".join([SETUP, PAYOFF])
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
