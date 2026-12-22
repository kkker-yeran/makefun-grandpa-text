#!/usr/bin/env python3
import argparse
import os

TEXT = "Grandpa here. Your grandma says I text too slow, so I sent this yesterday. Soup is ready, the dog has inspected it twice, and I still beat you at cards. Love you."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()
    assert TEXT.isascii(), "text must be ASCII"
    assert "  " not in TEXT, "no double spaces"
    assert "\n" not in TEXT, "one line only"
    assert len(TEXT) <= 200, len(TEXT)
    parent = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
