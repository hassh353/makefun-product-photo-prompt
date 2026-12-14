#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun entry.

Writes one reusable fill-in product-photo prompt formula plus one
filled example to /output/entry.txt (fallback ./entry.txt).
Gate: UTF-8, 1-780 characters, fewer than 120 words, with the locked
slots lighting, background, camera angle, lens, and style present.
"""
import os

ENTRY = (
    "FORMULA: Photograph [PRODUCT + colour/material] on "
    "[SURFACE: matte pale stone], [BACKGROUND: seamless warm-white], "
    "[LIGHTING: soft window light left, gentle fill right], "
    "[CAMERA ANGLE: 45-degree three-quarter], [LENS: 85mm], "
    "[STYLE: clean premium e-commerce]; sharp label, true colour, "
    "no hands, props, added text, watermark, or warped logo. "
    "Reuse: swap only product + colour. "
    "EXAMPLE: Photograph one centred amber glass serum dropper bottle, matte "
    "black cap on matte pale stone, seamless warm-white background, soft "
    "window lighting left with gentle fill, 45-degree three-quarter camera "
    "angle, 85mm lens, clean premium e-commerce style; sharp label, true "
    "colour, no hands, props, added text, watermark, or warped logo."
)

REQUIRED_SLOTS = ("lighting", "background", "camera angle", "lens", "style")


def check(entry: str) -> None:
    assert 1 <= len(entry) <= 780, f"length {len(entry)} outside 1-780"
    words = entry.split()
    assert len(words) < 120, f"{len(words)} words, must be under 120"
    lowered = entry.lower()
    for slot in REQUIRED_SLOTS:
        assert slot in lowered, f"missing locked slot: {slot}"
    assert "FORMULA" in entry and "EXAMPLE" in entry


def main() -> None:
    check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
