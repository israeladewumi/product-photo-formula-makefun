"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY_LINES = [
    "FORMULA: Studio photo of [PRODUCT: material+colour+detail], front facing camera, fills 80% of frame, centred on [BACKGROUND: seamless matte white], [ANGLE: 3/4 front, eye-level], [LENS: 85mm, f/8, ISO100, sharp edge-to-edge], [LIGHT: softbox 45deg left, white reflector right, soft shadow], [STYLE: premium e-commerce, true colour, negative space], [FORMAT: 4:5, sRGB]. Avoid: hands, text, logos, props, warped shape, glare, clutter.",
    "EXAMPLE: Studio photo of matte black ceramic mug, handle right, fills 80% of frame, centred on seamless matte white, 3/4 front eye-level, 85mm f/8 ISO100, softbox 45deg left, reflector right, soft shadow, premium e-commerce true colour, 4:5 sRGB. Avoid hands, text, logos, props, warped shape, glare, clutter.",
]

ENTRY = "\n".join(ENTRY_LINES)

MAX_CHARS = 780
MAX_WORDS = 119  # brief says under 120 words
REQUIRED_LABELS = [
    "FORMULA:",
    "EXAMPLE:",
    "[PRODUCT:",
    "[BACKGROUND:",
    "[ANGLE:",
    "[LENS:",
    "[LIGHT:",
    "[STYLE:",
    "[FORMAT:",
    "Avoid:",
]


def validate(text):
    """Fail loudly if the entry breaks the sealed gate or drops a slot."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"char count {len(text)} outside 1-{MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"word count {words} not under 120")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    missing = [label for label in REQUIRED_LABELS if label not in text]
    if missing:
        raise ValueError(f"missing required slot labels: {missing}")
    # Locked studio defaults must survive any future edit of the formula.
    for default in ("85mm", "f/8", "ISO100", "softbox 45deg", "seamless matte white", "4:5"):
        if text.count(default) < 2:  # once in FORMULA, once in EXAMPLE
            raise ValueError(f"locked default {default!r} missing from formula or example")
    return len(text), words


def main():
    chars, words = validate(ENTRY)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(ENTRY)
    with open(output_path, "r", encoding="ascii", newline="") as handle:
        read_back = handle.read()
    if read_back != ENTRY:
        raise ValueError("read-back mismatch: /output/entry.txt differs from ENTRY")
    print(f"wrote {output_path}: {chars} chars, {words} words (read-back verified)")


if __name__ == "__main__":
    main()
