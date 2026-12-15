"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe (<=800)."""
import os

RECIPE = """INSPIRED-BY SWEET IRIS PERFUME (10 g batch, original blend)
Weigh into a clean glass vial, in this order:
Base: praline accord 1.2 g, vanilla absolute 0.8 g, patchouli
oil 0.4 g, tonka bean absolute 0.3 g.
Heart: iris butter 0.6 g, jasmine absolute 0.5 g, orange blossom
absolute 0.4 g.
Top: blackcurrant absolute 0.3 g, pear accord 0.5 g.
Then add perfumer's alcohol 5.0 g. Total 10.0 g.
Mix: stir gently 1 minute, cap, shake 10 seconds. Macerate in a
dark cupboard 14 days, shaking once a day; the praline-vanilla
base rounds out after week one. Rest 2 days, then decant into a
spray bottle, leaving any sediment behind.
Safety: patch-test one spray inside the elbow, wait 24 hours
before wearing, and stop if it itches or reddens.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(len(RECIPE), "chars")


if __name__ == "__main__":
    main()
