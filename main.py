# Entry for "One Pound, One Perfect Banana Cake" — a make.fun recipe entry.
import os

TEXT = "One-Pound Banana Cake (every amount also in grams)\nWhisk 454g plain flour, 2 tsp baking soda, 1 tsp cinnamon, 1 tsp salt. Mash 454g very ripe bananas (about 4, black-spotted). Beat 454g soft butter with 454g sugar for 3 minutes until pale; beat in 454g beaten eggs (about 8 large), one splash at a time, then the bananas and 2 tsp vanilla. Fold dry into wet in three goes, just until no flour shows.\nBake in a lined 23cm tin at 175C (350F) for 55-65 minutes, until a skewer comes out clean. Cool 15 minutes in the tin, then turn out.\nVariations: (1) Fold in 100g chopped walnuts and 1 tsp espresso powder. (2) Swirl 150g cream cheese beaten with 2 tbsp sugar over the top before baking.\nTips: (1) Bananas must be heavily spotted or the crumb is bland. (2) Weigh shelled eggs - a pound in shells is not a pound of egg. (3) Stop folding the moment the flour vanishes; extra stirs toughen the cake."
LIMIT = 1000


def entry() -> str:
    text = TEXT.strip()
    assert text, "the recipe must not be empty"
    assert len(text) <= LIMIT, "the recipe is over the 1000 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
