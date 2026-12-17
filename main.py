"""Iced matcha latte in grams, at most 500 characters.

Ratio reasoning: 4g matcha to 60g water is a concentrated 1:15 whisk
that survives dilution from 120g ice; 180g milk keeps it a latte, not
green milk; 8g honey rounds bitterness without masking the tea.
The 75C tip matters most — boiling water scorches ceremonial matcha
into bitterness no sweetener fixes.
"""
from pathlib import Path

RECIPE = """Perfect Iced Matcha Latte (grams)
4g ceremonial matcha, 60g water at 75C, 8g honey, 180g cold milk, 120g ice.
1. Sift matcha into a bowl; add 20g of the water and whisk to a smooth paste.
2. Add remaining 40g water; whisk in an M shape 20 seconds until foamy.
3. Stir honey into the warm matcha until dissolved.
4. Fill a glass with ice, pour in milk, then slowly layer matcha over the top.
Tip: 75C, never boiling — hotter scorches matcha bitter. Stir, then drink within 10 minutes."""

if __name__ == "__main__":
    assert len(RECIPE) <= 500, len(RECIPE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
