#!/usr/bin/env python3
"""Write the entry: the single funniest one-line excuse for being late to work, as if spoken at the office door."""
import os

SENTENCE = "My alarm rang, my bed filed an appeal, and the snooze button ruled for the bed — case closed, so I'm late."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
