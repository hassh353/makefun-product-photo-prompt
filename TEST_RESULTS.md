# Test Results — The Product Photo Prompt Formula

All runs below were executed locally in this post-opening builder
session with `python3 main.py` from the project folder.

## Run 1 (initial entry)

```
wrote /output/entry.txt: 713 chars, 99 words
```

Verified by reading `/output/entry.txt` back as UTF-8: 713
characters, 99 words. `./entry.txt` was not created because
`/output` was writable (the fallback path is only used on `OSError`).

## Small edit

The example was tightened from "Photograph an amber glass serum
dropper bottle with matte black cap" to "Photograph one centred
amber glass serum dropper bottle, matte black cap" so the example
explicitly frames a single centred product.

## Run 2 (final entry, after edit)

```
wrote /output/entry.txt: 718 chars, 99 words
chars 718 words 99 utf8_bytes 718
lighting True
background True
camera angle True
lens True
style True
```

## Gate check

| Requirement | Result |
| --- | --- |
| Output at `/output/entry.txt`, UTF-8 | Pass (718 bytes, all ASCII) |
| Length 1–780 characters | Pass (718) |
| Under 120 words | Pass (99) |
| Locked slots: lighting, background, camera angle, lens, style | Pass (all present) |
| One formula + one filled example | Pass (`FORMULA:` / `EXAMPLE:`) |
| Reusable by swapping 1–2 words | Pass ("swap only product + colour") |
| Example actually photographable | Pass (single serum dropper bottle on stone, window light) |
| Fallback `./entry.txt` | Implemented via `OSError` handler; not triggered locally |

`main.py` also asserts the length, word-count, slot, and marker
checks before writing, and both runs exited cleanly with no
assertion errors.
