# Test results — The Product Photo Prompt Formula

Run locally on 2026-12-14 (after the 07:05 WIB opening), Python stdlib only.

## Run 1 — `python3 -P -s main.py`

```
wrote /output/entry.txt: 710 chars, 99 words
```

`/output` was writable on this machine, so no local `entry.txt` appeared;
the file at `/output/entry.txt` was read back and verified: 710 chars,
99 words, valid UTF-8.

Fallback path tested separately by importing `main.py` with
`os.makedirs` patched to raise `OSError`: `write_entry` wrote
`./entry.txt` in the working directory (712 bytes on disk; the degree
sign is two UTF-8 bytes).

## Edit, then run 2 — `python3 -P -s main.py`

Added the square-crop decision to the ANGLE slot ("fills 75% of a square
frame") and to the example ("eye-level three-quarter square crop"), since
marketplace listings are square and the brief rewards locking every
photographic decision.

```
wrote /output/entry.txt: 731 chars, 103 words
```

## Gate check (asserted in `main.py` on every run, and re-verified by
reading `/output/entry.txt` back)

- UTF-8 text, not only white space: yes.
- Length 731 characters: within the 1–780 gate.
- 103 words: under the brief's 120-word limit.
- Locked slots present: `[PRODUCT`, `[SURFACE:`, `[BACKGROUND:`,
  `[LIGHTING:`, `[ANGLE:`, `[LENS:`, `[STYLE:`, plus `EXAMPLE:`.
- Deterministic: the entry is a constant string; no network, no input,
  no randomness.
