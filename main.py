entry = """SANTAL-INSPIRED KITCHEN FORMULA (10 g concentrate)

TOP: cardamom oil 0.30 g, violet leaf absolute (10% dilution) 0.20 g
HEART: iris butter 0.40 g, violet flower accord 0.30 g, papyrus oil 0.20 g
BASE: Australian sandalwood oil 2.60 g, Virginia cedarwood oil 1.40 g,
ambroxan (10% in DPG) 2.80 g, Iso E Super 1.20 g, leather accord 0.40 g,
benzoin resinoid 0.20 g
Total concentrate: 10.00 g. The ambroxan-sandalwood core (over half the
blend) gives the dry, creamy, skin-hugging wood; cardamom and violet leaf
keep the opening green and spicy instead of sweet.

DILUTION: 18% parfum. Stir 10 g concentrate into 45.6 g perfumer's alcohol
(96% ethanol) for about 55 g finished fragrance. For a softer cologne,
use 12%: 10 g into 73 g alcohol.

METHOD: 1) Warm the sandalwood, benzoin and iris butter in a water bath
until pourable. 2) Add base, then heart, then top, stirring 2 minutes
between layers. 3) Rest the concentrate 48 hours, then add alcohol.
4) Macerate sealed, dark and cool for 4 weeks, shaking gently twice a
week; chill 24 hours and paper-filter if hazy. 5) Bottle in amber glass.

SAFETY: Patch-test one spray on the inner forearm and wait 24 hours before
wearing; stop if redness or itching appears. Keep away from eyes, broken
skin and children; flammable until dry. This is an inspired-by home blend,
not the original product."""
assert "SAFETY" in entry and "10.00 g" in entry
with open("/output/entry.txt", "w") as f:
    f.write(entry)
