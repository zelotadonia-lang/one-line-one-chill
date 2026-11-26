#!/usr/bin/env python3
"""One Line, One Chill — writes a single horror line to /output/entry.txt."""

import os

LINE = "The baby monitor picked up singing at 4 a.m., and we don't have a baby anymore."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
