"""One egg, one smart upgrade, plain text under 180 characters.

Options were scored on the judge brief: instant craving, simplicity,
flavor punch, and an addition that feels smart rather than gratuitous.
"""
import os

IDEAS = {
    "chili crisp": "Fry one egg in a spoonful of chili crisp until the edges lace and crisp, yolk still runny; spoon the hot chili oil over the top and eat it straight from the pan with toast.",
    "miso butter": "Baste one egg in miso butter and serve it on hot rice.",
    "pesto": "Swirl pesto into the pan, crack in one egg, cover until set.",
}


def best():
    weights = {"chili crisp": 9, "miso butter": 7, "pesto": 6}
    name = max(weights, key=weights.get)
    return IDEAS[name]


if __name__ == "__main__":
    text = best()
    assert 1 <= len(text) <= 180
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    handle = open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8")
    handle.write(text + "\n")
    handle.close()
