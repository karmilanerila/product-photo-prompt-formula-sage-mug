"""Write the product-photo prompt formula entry.

The formula locks every photographic decision as a bracketed slot so a
seller only swaps product words, never the studio setup. The filled
example resolves every slot into one shootable scene.
"""

import os

FORMULA = (
    'Formula: "[PRODUCT], [MATERIAL/FINISH], centered hero on '
    "[BACKGROUND], [LIGHTING: key + fill], [ANGLE], [LENS], [STYLE], "
    "fills 80% frame, true colour, label sharp, soft contact shadow, "
    'no props/hands/added text. Swap only brackets."'
)

EXAMPLE = (
    'Example: "Matte sage ceramic mug, centered hero on warm ivory '
    "seamless, large softbox upper-left + white bounce right, "
    "30-degree three-quarter, 85mm f/8, clean editorial e-commerce, "
    "fills 80%, true colour, soft shadow, glazed rim highlight, "
    'no props."'
)


def build_entry():
    """Join formula and example, checking the competition limits."""
    text = FORMULA + "\n" + EXAMPLE
    assert 1 <= len(text) <= 780, "entry must fit the 780-character gate"
    assert len(text.split()) < 120, "entry must stay under 120 words"
    for slot in ("[BACKGROUND]", "[LIGHTING", "[ANGLE]", "[LENS]", "[STYLE]"):
        assert slot in FORMULA, "missing locked slot: " + slot
    # The example must resolve the slots, not repeat the placeholders:
    # a named backdrop, a key-plus-fill setup, a degree angle, a lens
    # with aperture, and a named style all have to be present.
    for resolved in ("ivory seamless", "softbox upper-left",
                     "white bounce right", "30-degree", "85mm f/8",
                     "editorial e-commerce"):
        assert resolved in EXAMPLE, "example leaves slot open: " + resolved
    assert "[" not in EXAMPLE, "example must be fully filled in"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = build_entry().encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
