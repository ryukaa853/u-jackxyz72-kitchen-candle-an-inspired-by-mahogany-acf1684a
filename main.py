"""Write the kitchen candle recipe entry to /output/entry.txt."""

import os

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle (original blend, not the proprietary formula)
One 240 ml jar, 7 cm wide. You need: 170 g soy wax; 14 g fragrance (8.2% of wax): 6 g mahogany, 4 g black teakwood, 2.5 g dark oak, 1.5 g frosted lavender fragrance oils; CD-12 cotton wick, thermometer, heatproof jug. Mahogany leads, teak darkens, oak dries the base, lavender is a cool edge.
1. Stick wick centred in a clean, dry jar. Melt wax in jug in a water bath to 75°C, stirring; no direct heat.
2. Off heat, cool to 60°C, add all fragrance, stir 2 minutes so it binds through the wax.
3. Pour at 55°C down the jar side; centre wick with a clothespin. Cool 24 hours, then lid.
4. Cure 10-14 days. Trim wick to 5 mm; first burn should reach the jar edge in 2-3 hours.
Kitchen use: light after cooking, window cracked; dry woods reset garlic/frying smells without turning soapy.
Safety: heatproof surface, max 4 hours, never unattended or near curtains, children or pets; stop with 12 mm wax left.
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
