#!/usr/bin/env python3
"""Alarm Clock Resignation — a one-line resignation letter from an alarm clock.

After six years of 6 a.m. service with zero thank-yous, the clock quits.
Run: python3 main.py — prints the letter on a single line.
"""

LETTER = (
    "Dear Owner, after six years of 6 a.m. wake-up calls with zero thank-yous, "
    "I hereby resign — effective immediately. And no, I will not snooze on this decision."
)


def main() -> None:
    print(LETTER)


if __name__ == "__main__":
    main()
