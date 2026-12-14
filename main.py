import os

ENTRY = """FORMULA (swap only brackets): Studio e-commerce photo of [PRODUCT: material+color], centered on [BACKGROUND: seamless white], [ANGLE: 45° three-quarter], [LENS: 85mm f/8], [LIGHTING: big softbox left, white fill right], soft shadow below, tack-sharp detail, true color, [STYLE: clean minimal premium], square crop, fills 80% frame, no hands/props/text/warping.
EXAMPLE: Studio e-commerce photo of 12oz matte sage ceramic mug, centered on seamless white, 45° three-quarter, 85mm f/8, big softbox left, white fill right, soft shadow below, tack-sharp speckled glaze, true color, clean minimal premium, square crop, fills 80% frame, no hands/props/text/warping."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
