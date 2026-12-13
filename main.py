import os

RECIPE = """Citrus Rose Veil — a Coco Mademoiselle-inspired 10 ml spray

You need: a 10 ml glass spray bottle, small funnel, 9 ml perfumer's alcohol (or high-proof vodka), and 20 drops of oil total.

Base first: 1 drop patchouli, 1 vetiver, 1 vanilla, 1 white-musk fragrance oil. Heart: 4 rose, 3 jasmine, 2 lychee fragrance oil. Top: 4 bergamot (FCF, sun-safe), 3 Sicilian orange. My twist: hold back 2 bergamot drops. Roughly 10% strength — gentle for beginners.

Add alcohol, cap, roll gently. Rest in a dark cupboard 7 days, rolling daily; on day 3 add the held-back bergamot for fresh sparkle over the rose. Label with the date.

Patch-test inside your elbow; wait 24 hours before wearing. Keep from flame and eyes; never drink it. Two spritzes: bright orange, rosy lychee, then soft vanilla-musk.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
