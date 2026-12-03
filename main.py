#!/usr/bin/env python3
"""One-Star Earth: a disappointed alien tourist's one-star review of Earth.

Writes the review to /output/entry.txt. Deterministic, offline, no secrets.
"""
from pathlib import Path

REVIEW = (
    "Security made me remove my shoes, my belt and my sense of self, "
    "and the shuttle still left without me. "
    "One star: the planet runs like a budget airline with worse legroom."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
