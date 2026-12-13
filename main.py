from pathlib import Path


RECIPE = """Rouge Air: DIY 10 ml spray
Original interpretation of Baccarat Rouge 540's public notes, not its formula.
Get chemicals, oils, absolutes and perfumer's alcohol from Perfumer's Apprentice, Pell Wall or Creating Perfume. Use a clean glass vial and graduated syringe. Stocks are v/v in alcohol except ambroxan: 10% w/v in DPG; ethyl maltol: 10% w/v in alcohol. Buy stocks or prepare first.
Base first: ambroxan stock 0.65 ml (ambergris), cedarwood oil 0.04 ml (cedar), fir balsam absolute 10% 0.08 ml, oakmoss absolute 1% 0.02 ml, ethyl maltol stock 0.10 ml (sugar cane/cotton candy).
Heart: add Iso E Super 0.45 ml (amberwood), Hedione 0.53 ml. Top: jasmine absolute 10% 0.10 ml, Safraleine 1% 0.03 ml (saffron). Stir each layer. Total 2.00 ml; rest capped 24 hours, then add 8.00 ml perfumer's alcohol.
Bottle, label/date; age 3-4 weeks dark, shaking gently daily. Spray once on skin; store capped, cool, away from light/flames.
Patch test; keep saffron/oakmoss low; use IFRA-compliant oakmoss."""


def main():
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip()
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
