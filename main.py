import os

RECIPE = (
    "Midnight Miso-Honey Toast\n"
    "Start with 1 thick slice of sourdough. You also need 1 tablespoon butter, "
    "1 teaspoon white miso, 2 teaspoons honey, and a pinch of cinnamon.\n"
    "Toast the bread until the edges are deep gold and crisp. Melt the butter "
    "in a mug (20 seconds in a microwave works), stir in the miso and honey "
    "until glossy, then spoon it over the hot toast so it sinks into every "
    "crackle. Dust with cinnamon, wait 30 seconds for the top to turn sticky "
    "and caramel-shiny, and eat warm: shattering crust, soft center, salty "
    "miso depth under sweet honey warmth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
