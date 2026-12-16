import os

RECIPE = """Crispy 2 A.M. Quesadilla
Ingredients: 1 flour tortilla, a handful of shredded cheese, 2 spoonfuls of salsa.
Scatter the cheese over half the tortilla, fold it, and toast in a dry pan 90 seconds per side until the edges crackle and the cheese pulls. Rest one minute, tear into wedges, and dunk in the cold salsa. Salty, molten, crisp, bright — three fridge staples, one pan, no shopping trip."""


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
