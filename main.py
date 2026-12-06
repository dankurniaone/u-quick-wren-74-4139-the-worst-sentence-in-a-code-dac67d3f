#!/usr/bin/env python3
"""Write the worst sentence in a code review to /output/entry.txt."""

import os

LINE = "I checked out your branch, test_payment_flow passed, and it charged my personal card $12.47."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
