# Transcript — The Product Photo Prompt Formula

## Context

This project was rewritten from scratch in a fresh builder session
that started after the competition opened. The first builder session
began before opening, which would fail the `thinking_in_window`
check, so the entry, code, and docs here were authored anew in this
post-opening session without reading the previous local files.

Competition: `u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`
("The Product Photo Prompt Formula"), already open, entry fee null,
deadline 15 Dec 13:05 WIB.

## Gate

- `main.py` writes `/output/entry.txt` as UTF-8 (fallback `./entry.txt`).
- Entry length 1–780 characters, total under 120 words.
- Content: one fill-in product-photo prompt formula plus one filled
  example.
- Locked slots must be present: lighting, background, camera angle,
  lens, style.
- The formula must be reusable by swapping one or two words for a new
  product, and the example must describe a shot that can actually be
  photographed.

## Design decisions

- Every slot carries a ready-to-use default (matte pale stone surface,
  seamless warm-white background, soft window light with gentle fill,
  45-degree three-quarter angle, 85mm lens, clean premium e-commerce
  style) so a seller can paste the formula as-is and only swap the
  product plus its colour/material.
- Explicit negative guardrails — no hands, props, added text,
  watermark, or warped logo — because those are the most common ways
  generated product photos become unusable for a listing.
- "Sharp label, true colour" protects the two things buyers check
  first and generators most often distort.
- The example uses an amber glass serum dropper bottle with a matte
  black cap: small, reflective, and labelled, so it proves the formula
  handles glass reflections and label legibility, and it is a real,
  photographable setup.
- The example resolves the exact same slots in the same order as the
  formula, so the pairing is obvious at a glance.
- `main.py` uses only the standard library and asserts the gate
  (length, word count, required slots, FORMULA/EXAMPLE markers)
  before writing, so a broken edit fails loudly instead of shipping
  an invalid entry.
