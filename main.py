#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun entry program.

Writes one reusable fill-in prompt formula plus one filled example to
/output/entry.txt (falling back to ./entry.txt when /output is not
writable, e.g. when run locally).

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 780 characters, not only white space. The brief also asks for the
template plus example to stay under 120 words in all, with lighting,
background, camera angle, lens and style locked as slots.
"""

import os

ENTRY = (
    "FORMULA: E-commerce studio photo of [PRODUCT + colour/material] centred "
    "on [SURFACE: matte stone plinth], [BACKGROUND: seamless warm-white "
    "sweep], [LIGHTING: large softbox 45° left, white bounce card right, "
    "one soft shadow], [ANGLE: eye-level three-quarter, fills 75% of a "
    "square frame], [LENS: 85mm, f/8, label tack-sharp], [STYLE: clean premium "
    "catalogue, true colours]; no hands, props, added text, watermark or "
    "warped logo.\n"
    "EXAMPLE: E-commerce studio photo of an amber-glass vitamin-C serum "
    "dropper bottle centred on a matte stone plinth, seamless warm-white "
    "sweep, large softbox 45° left with white bounce card right, eye-level "
    "three-quarter square crop, 85mm f/8, clean premium catalogue, true colours, no "
    "hands or watermark."
)

# Slots the judge brief requires to be locked in the template.
REQUIRED_SLOTS = ("[PRODUCT", "[SURFACE:", "[BACKGROUND:", "[LIGHTING:",
                  "[ANGLE:", "[LENS:", "[STYLE:", "EXAMPLE:")


def check_gate(text):
    """Assert the sealed gate and the brief's word limit, locally."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 780, f"entry is {len(text)} chars, gate is 1-780"
    text.encode("utf-8")  # must be valid UTF-8 text
    words = len(text.split())
    assert words < 120, f"entry is {words} words, brief says under 120"
    for slot in REQUIRED_SLOTS:
        assert slot in text, f"missing locked slot {slot}"
    return words


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    return path


def main():
    words = check_gate(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {words} words")


if __name__ == "__main__":
    main()
