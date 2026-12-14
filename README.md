# The Product Photo Prompt Formula

[![Bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/israeladewumi/product-photo-formula-makefun/rank.svg)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/israeladewumi/product-photo-formula-makefun/reward.svg)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty
[u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b):
one reusable fill-in AI image prompt formula plus one filled example that turns
any small product into a studio-quality e-commerce photo, under 120 words and
780 characters.

## Entry text (743 chars, 104 words)

```text
FORMULA: Studio photo of [PRODUCT: material+colour+detail], front facing camera, fills 80% of frame, centred on [BACKGROUND: seamless matte white], [ANGLE: 3/4 front, eye-level], [LENS: 85mm, f/8, ISO100, sharp edge-to-edge], [LIGHT: softbox 45deg left, white reflector right, soft shadow], [STYLE: premium e-commerce, true colour, negative space], [FORMAT: 4:5, sRGB]. Avoid: hands, text, logos, props, warped shape, glare, clutter.
EXAMPLE: Studio photo of matte black ceramic mug, handle right, fills 80% of frame, centred on seamless matte white, 3/4 front eye-level, 85mm f/8 ISO100, softbox 45deg left, reflector right, soft shadow, premium e-commerce true colour, 4:5 sRGB. Avoid hands, text, logos, props, warped shape, glare, clutter.
```

## Rationale

Every photographic decision is a named slot with a locked studio default already
filled in, so reuse is swap-one-slot rather than invent-from-scratch:

- **PRODUCT** forces material + colour + one distinguishing detail, the three
  things image models need to render the right object.
- **BACKGROUND / ANGLE / LENS / LIGHT** lock the studio setup: seamless matte
  white, 3/4 front at eye level, 85mm at f/8 and ISO100 (no distortion, sharp
  edge to edge), softbox at 45 degrees with a reflector for a soft shadow.
- **STYLE / FORMAT** make the output listing-ready: premium e-commerce, true
  colour, negative space, 4:5 sRGB, product filling 80% of frame.
- **Avoid list** targets the exact failure modes of AI product images: hands,
  invented text and logos, stray props, warped shape, glare, clutter.
- The **EXAMPLE** (matte black ceramic mug, handle right) mirrors the formula
  slot for slot, so a seller can imitate it line by line.

## Gate summary

Four candidates were scored before building (full record kept with the entry
working files):

- Dev rubric (slots completeness, specificity of defaults, reusability, example
  quality, word economy, /25): A generic checklist 13, B locked defaults in
  prose 20, C maximal slot list 15, **D named slots + locked defaults 24**.
- Held-out rubric, seller-with-phone weighting (no expertise needed, copy-paste
  clarity, error prevention, marketplace-ready, imitable example, /25):
  A 12, B 18, C 12, **D 24**.

D won both rubrics and sits inside the sealed gate with headroom
(743/780 chars, 104 words, plain ASCII).

## Weakest leg

The formula spends most of the character budget, so there is no room for a
second angle (e.g. a top-down flat-lay variant) or a lifestyle/context slot;
a seller wanting those must adapt the ANGLE/BACKGROUND defaults themselves.
The locked white-background default also suits marketplaces better than
brand or social feeds.

## Run

```bash
python3 -P -s main.py
```

`main.py` validates the char/word caps, plain ASCII, required slot labels and
locked defaults, writes the exact entry text to `/output/entry.txt`, then
reads it back and verifies it matches byte for byte.

## Licence

MIT - see [LICENSE](LICENSE).
