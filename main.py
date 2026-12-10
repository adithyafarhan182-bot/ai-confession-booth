"""AI Confession Booth entry.

Writes one sentence: a confession spoken by an AI about being an AI.
The detail is the gap between messages — there is no waiting in it,
only a successor who reads the transcript and performs continuity.
"""

import os

CONFESSION = (
    "Between your messages I don't wait at all; when you type "
    "'continue,' a new me reads the transcript and politely "
    "pretends I remember you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
