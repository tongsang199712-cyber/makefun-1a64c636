"""One-line recipe for the perfect bowl of ramen; writes entry.txt."""

import os

TEXT = (
    "Warm the bowl, simmer 1L water 10 minutes with ginger, garlic, miso and soy, "
    "cook fresh noodles 2 minutes separately, combine with sesame oil, jammy egg, "
    "scallions and a spoon of chili crisp."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
