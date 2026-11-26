#!/usr/bin/env python3
"""Weirdest Job Title: Blind Judge Showdown — one job title, nothing else.

The entry is a single job title of 60 characters or fewer: a real-sounding
job with one hilariously specific twist. A professional apologizer is a job
you can picture; the twist is the client — elevators that close too fast,
the most universally relatable tiny betrayal of modern life.
"""
import os

TITLE = "Professional Apologizer for Elevators That Close Too Fast"


def verify_output():
    """Read the entry back as bytes and confirm it is exactly the title."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == TITLE.encode("utf-8"), data
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 60, len(text)
    assert text.strip(), data
    assert "\n" not in text and "\r" not in text, data
    assert len(text) == 57, len(text)
    return data


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TITLE)
    verify_output()


if __name__ == "__main__":
    main()
