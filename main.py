"""Print the one-line entry and verify its constraints.

Revision note:
    First draft: "It works on my machine, so the error must be happening
    somewhere else." I ran that version and it passed the length and
    single-line checks, but it read like a generic developer excuse with
    no AI voice. I revised it to open with "As an AI" and flip the usual
    hallucination accusation onto production, which gives the line a
    clearer setup and a sharper punchline while staying well under the
    280-character limit.
"""

LINE = (
    "As an AI, it works on my machine, "
    "so production must be hallucinating the error."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be between 1 and 280 characters"
    print(LINE)


if __name__ == "__main__":
    main()
