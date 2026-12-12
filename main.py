#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Dear friend,
I know that sick, quiet feeling — staring at the phone at 1 a.m., refreshing a balance that will not come back, already rehearsing how to tell people. I sent my first $60 to the wrong network and refreshed for an hour, as if hope were a confirm button.
Here is the one thing it taught me: in crypto, the send button is the trade. Everything before it is thinking; everything after it is weather. So now I read the address and network out loud, like a pilot, before I tap.
You are not careless, and you are not finished. You paid tuition everyone here pays once. Sleep, eat, then come back smaller and slower. I will be here.
— me"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LETTER)
    except OSError:
        print(LETTER)


if __name__ == "__main__":
    main()
