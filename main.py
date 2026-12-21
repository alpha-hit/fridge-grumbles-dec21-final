#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM - one-line entry.

Draft angles considered in-session:
  A) night-shift worker: eleven years, zero weekends, cheese as weather.
  B) leftovers with legal claims: lasagna hires a lawyer, mustard testifies.
  C) condiment audit: 14 condiments, 3 expired, still no cake.
The legal-claims angle is the freshest and most specific, so it ships.
"""

TITLE = "The Lasagna Retained Counsel"

LINE = (
    "The lasagna from March 9th retained a lawyer, the mustard "
    "agreed to testify, and I'm stuck housing the evidence at 2 AM."
)


def grumble() -> str:
    """Return the fridge's single complaint, at most 139 characters."""
    line = " ".join(LINE.split())
    if not line or "\n" in line or len(line) > 139:
        raise ValueError(f"line must be one line of at most 139 chars: {len(line)}")
    return line


def main() -> None:
    print(grumble())


if __name__ == "__main__":
    main()
