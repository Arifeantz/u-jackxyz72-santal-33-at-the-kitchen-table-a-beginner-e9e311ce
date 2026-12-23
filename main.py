import os

ENTRY = """Santal 33 at the kitchen table (100g, about 17% perfume)

Weigh into an amber bottle (0.01-gram scale): perfumer's alcohol 83.4g;
sandalwood oil/accord 5.5g; cedarwood oil 2.5g; ambrox (ambroxan) accord
2.2g; iris (orris) accord 2.0g; leather accord 1.6g; papyrus accord 1.4g;
violet accord 0.8g; cardamom oil 0.6g. Total 100.0g. Sandalwood leads;
iris powders it, leather dries it, cardamom is just a green spark.

1. Tare the bottle, add oils/accords first (fresh pipette each), swirl.
2. Add alcohol, cap, shake 30 seconds, label with the date. 3. Macerate
3 weeks in a dark cupboard, shaking gently every 2-3 days, then rest
48 hours. Still harsh? Wait another week: cedar and leather settle last.

Patch-test first: dab a little inside the elbow, wait 24 hours, and do not
wear it if skin reddens or itches. Never put neat oils on skin. Keep from
eyes, flame and children; avoid broken skin; check supplier IFRA limits,
especially cardamom and cedar."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
