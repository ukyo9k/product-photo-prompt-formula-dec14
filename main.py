import os

ENTRY = """FORMULA (swap only brackets): Studio e-commerce photo of [PRODUCT: material+color], centered on [BACKGROUND: seamless white], [ANGLE: 45° three-quarter], [LENS: 85mm f/8], [LIGHTING: big softbox left, white fill right], soft shadow below, tack-sharp detail, true color, [STYLE: clean minimal premium], square crop, fills 80% frame, no hands/props/text/warping.
EXAMPLE: Studio e-commerce photo of 12oz matte sage ceramic mug, centered on seamless white, 45° three-quarter, 85mm f/8, big softbox left, white fill right, soft shadow below, tack-sharp speckled glaze, true color, clean minimal premium, square crop, fills 80% frame, no hands/props/text/warping."""


def validate(text):
    """Guard the entry against the bounty's length limits before writing."""
    assert text.strip(), "entry must not be empty"
    assert 1 <= len(text) <= 780, f"entry must be 1-780 chars, got {len(text)}"
    words = len(text.split())
    assert words < 120, f"entry must be under 120 words, got {words}"
    return text


def main():
    # Validate first so a malformed entry fails loudly instead of
    # silently producing an out-of-spec file.
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
