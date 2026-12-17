"""Write the inspired-by Libre kitchen perfume recipe to /output/entry.txt."""

import os

TEXT = (
    "Original inspired-by Libre, one 30 g bottle (not the proprietary "
    "formula). Use a 0.01 g scale. Weigh into a clean glass bottle: "
    "perfumer's alcohol 25.4 g. Top: mandarin oil 0.5 g, blackcurrant "
    "bud oil 0.3 g, petitgrain oil 0.3 g, lavender oil 0.4 g. Heart: "
    "lavender oil 0.5 g, orange blossom oil 0.6 g, jasmine oil 0.4 g. "
    "Base: musk accord 0.5 g, vanilla oil 0.4 g, cedarwood oil 0.4 g, "
    "ambergris accord 0.3 g. Cap and roll gently 1 minute; rest in a "
    "dark cupboard 14 days, rolling once daily, then spray. Safety: "
    "patch-test one spray on your inner elbow and wait 24 hours; do "
    "not use if it itches or reddens."
)
MAX_CHARS = 800


def main() -> None:
    assert "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isascii()
    assert "patch-test" in TEXT and " g" in TEXT
    assert 1 <= len(TEXT) <= MAX_CHARS
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
