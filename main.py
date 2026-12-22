import os

ENTRY = (
    "Golden Hour Orchard (10 ml, inspired-by, not the original formula). "
    "Use pre-diluted fragrance oils. Base: 2 drops musk, 2 vanilla, 1 cedar, 1 blackberry. "
    "Heart: 3 jasmine, 2 lily-of-the-valley, 2 tuberose, 2 freesia, 2 rose, 1 orchid, 1 plum, 1 violet. "
    "Top: 3 pear, 2 melon, 2 magnolia, 2 peach, 2 mandarin, 2 bergamot. "
    "Pour 8 ml perfumer's alcohol into a clean 10 ml spray bottle, stir in the base, then the heart, then the top, swirling 20 seconds after each layer. "
    "Seal it in a dark cupboard for 14 days to macerate, shaking gently every other day, so the bright pear and citrus settle into the jasmine heart and warm musk-vanilla base. "
    "Patch-test one spray inside your elbow and wait 24 hours before wearing it; skip it if your skin itches or reddens."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
