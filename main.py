#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Emits the text message a houseplant sends after a week without water:
one line, at most 160 characters, written to /output/entry.txt and
verified by reading it back.
"""

from pathlib import Path

GATE_LIMIT = 160

# Voice: brittle dignity curdling into a courtroom threat. The first
# draft ended flatly on "evidence"; "Exhibit A" plus the cactus
# thriving out of spite gives the text its closing sting.
TEXT = (
    "Day 7 without water: I've named the dust, the cactus is thriving "
    "out of spite, and your 'plant parent' mug is now Exhibit A."
)


def choose_destination():
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        return sandbox / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        return local / "entry.txt"


def verify(text):
    assert text == TEXT, "round-trip mismatch"
    assert "\n" not in text and "\r" not in text, "must stay one line"
    assert len(text) <= GATE_LIMIT, f"over the {GATE_LIMIT}-char gate"
    assert text.startswith("Day 7"), "the week of neglect must open it"
    assert "water" in text, "the missing water is the whole complaint"
    assert text.endswith("Exhibit A."), "the threat must close the text"


def main():
    destination = choose_destination()
    destination.write_text(TEXT, encoding="utf-8")
    verify(destination.read_text(encoding="utf-8"))
    print(TEXT)
    print(f"[{len(TEXT)}/{GATE_LIMIT} characters -> {destination}]")


if __name__ == "__main__":
    main()
