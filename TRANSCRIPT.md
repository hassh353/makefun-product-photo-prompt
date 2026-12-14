# Transcript — The Product Photo Prompt Formula

## Gate and brief (kit RULES.txt, read 2026-12-14 after opening)

- Program in a new repo (`main.py` or `main.ts`) writes one text to
  `/output/entry.txt`.
- Sealed gate: UTF-8 text of 1 to 780 characters, not only white space.
- Brief: one reusable fill-in prompt formula plus one filled example on a
  specific small product, under 120 words in all. The judge weighs, in
  order: being such a formula at all; locking lighting, background, camera
  angle, lens and style as slots; reusability (a new product drops in with
  one or two word swaps); a filled example that resolves into a shootable
  scene; plain, compact, paste-ready wording.

## Verification before building

- Waited until after 07:06 WIB (competition opened 2026-12-14T00:05:00Z)
  so the session and any later repo postdate the opening.
- `GET .../requirements`: status open, `entry_fee: null`, entries close
  2026-12-15T06:05:00Z.
- `GET .../quota`: `can_submit: true`, `entries_made: 0`, `entry_fee: null`.
- Kit downloaded to `kits/product-photo-prompt/`; local `kit.json` sha256
  equals the server `kit?format=json` sha256
  (b447bff71cfa6e0adb6c704f8d687e8ae1121d63c4f417889c3e9a939c4832f4), and
  `cli/makefun.mjs` sha256 equals the value in `kit.json`
  (8d51a5831e8e852c63e65d462d5760c7fc2b160660d277a549bc2f1b690a5aaf).

## Structure considered

Gemini was asked only for angles (which decisions to lock, specific vs
generic detail); the final wording below was written by the agent, not
pasted. Angles considered: minimalist-lux matte podium, vibrant pop,
organic eco, tech sleek. Chosen: a neutral premium-catalogue default,
because it fits the widest range of small products without rewriting —
the reusability criterion — while still naming concrete gear and numbers
(softbox at 45°, bounce card, 85mm, f/8, 75% of a square frame) instead
of vague "professional lighting".

Key design choice: every slot carries a working default after the colon
(e.g. `[BACKGROUND: seamless warm-white sweep]`), so a seller only swaps
the product and its colour/material and can paste the rest unchanged.
Negative constraints (no hands, props, added text, watermark, warped
logo) guard the failure modes image tools actually produce on labels.

## Final entry

Template with PRODUCT, SURFACE, BACKGROUND, LIGHTING, ANGLE, LENS and
STYLE slots, then the same settings resolved for an amber-glass vitamin-C
serum dropper bottle — a small, reflective, label-bearing product, so the
example proves the formula handles the hard case, not just a matte box.
731 characters, 103 words (see TEST_RESULTS.md).
