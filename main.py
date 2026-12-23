"""Write the beginner Santal 33 kitchen-table recipe to entry.txt."""

import os

GRAMS = [5.0, 3.5, 2.5, 2.0, 2.0, 1.5, 1.0, 0.8, 0.7, 0.5, 80.5]

PARTS = [
    "Kitchen-table Santal 33 (inspired, 100g). Need: 0.01g scale, glass bottle, strips.\n",
    "Weigh in order, tare between: Iso E Super 5.0g, Ebanol (sandalwood) 3.5g, ",
    "Ambrox Super 2.5g, Hedione 2.0g, Atlas cedarwood 2.0g, ",
    "iris butter 10% in DPG 1.5g, papyrus (Cyperus) oil 1.0g, cardamom oil 0.8g, ",
    "violet leaf 1% in DPG 0.7g, leather accord 0.5g, perfumer's alcohol 80.5g. ",
    "Total 100.0g. Aim \u00b10.05g; leather/violet \u00b10.02g.\n",
    "1) Alcohol in bottle first, add Ambrox, cap, shake 2 min. ",
    "Cloudy? Warm in 30C water 10 min, never flame, shake again.\n",
    "2) Add Iso E, Ebanol, cedar, Hedione; shake 1 min. ",
    "Iris, papyrus, cardamom, violet, leather last.\n",
    "3) Cap, label/date, dark cupboard. Shake 10 sec daily x7, then leave. ",
    "Cure 4 weeks; strip-test days 7/14/28, no skin before day 14. ",
    "Sharp cardamom early is normal; judge day 28. ",
    "Too green next batch: violet 0.4g, alcohol 80.8g.\n",
    "Patch test: 1 spray inner elbow, wait 24h. ",
    "Itch/red/burning = wash off, do not wear. Avoid eyes/broken skin; flammable.",
]

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = "".join(PARTS)
    assert round(sum(GRAMS), 1) == 100.0
    assert 1 <= len(text) <= 1000
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
