"""Write the judged text to /output/entry.txt (standard library only).

The card is 800 characters: inside the 600-950 target and the 1000 cap.
"""
import os

TEXT = 'MIDNIGHT TUNA-CHILI CRISP RICE (1 bowl, 10 min)\nIngredients: 1 cup cooked rice (or 90 g instant noodles), 1 small tuna can (95 g, drained), 1 egg, 2 tsp chili crisp, 1 tbsp soy sauce, 1 tsp sugar, 1 tsp vinegar or lime, 2 tbsp frozen peas or sweetcorn, 1 spring onion if you have it.\nMethod:\n1. Fry the egg in 1 tsp oil until the edges crisp; set aside.\n2. Same pan, medium heat: tuna + peas, 2 minutes, breaking the tuna into chunks.\n3. Add rice, soy, sugar and vinegar. Toss 3 minutes until hot and slightly glossy (ratio: 1 tbsp soy : 1 tsp sugar : 1 tsp acid keeps it balanced, never harsh).\n4. Bowl it, egg on top, chili crisp over everything, spring onion last.\nPro tip: a spoon of mayo or a knob of butter stirred in at the end rounds the chili heat and makes it taste like you planned dinner.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
