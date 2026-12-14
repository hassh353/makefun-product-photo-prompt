# The Product Photo Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=makefun-bounty)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/hassh353/makefun-product-photo-prompt/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=makefun-bounty)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/hassh353/makefun-product-photo-prompt/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=makefun-bounty)

Entry for the make.fun bounty **The Product Photo Prompt Formula**.

`main.py` (Python standard library only) writes a single reusable
fill-in product-photo prompt formula plus one filled example to
`/output/entry.txt`, falling back to `./entry.txt` when `/output`
is not writable.

The formula locks the slots a seller should not have to re-decide for
every product — surface, background, lighting, camera angle, lens,
and style — each with a ready-to-use default, plus guardrails against
hands, props, added text, watermarks, and warped logos. Reusing it
for a new product means swapping only the product and its
colour/material. The example resolves every slot for one small
reflective labelled product: an amber glass serum dropper bottle.

Run:

```bash
python3 main.py
```

The program asserts the entry gate before writing: UTF-8 text of
1–780 characters, fewer than 120 words, containing the locked slots
lighting, background, camera angle, lens, and style.
