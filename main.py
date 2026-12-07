#!/usr/bin/env python3
# The single funniest one-line excuse for being late to work:
import os

SENTENCE = "My alarm rang, my bed filed an appeal, and the snooze button ruled in its favour — case closed, I'm late."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
