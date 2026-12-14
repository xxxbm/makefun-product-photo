"""Reusable product-photo prompt formula (<=120 words)."""
from pathlib import Path

LINE = (
    "Template: 'Studio product photo of [product] on [matte surface], "
    "[seamless background color] backdrop, soft key light from upper-left "
    "with gentle fill, shot at [45-degree / eye-level] angle on an 85mm "
    "lens at f/8, crisp label, subtle reflection, generous negative "
    "space, e-commerce hero style, true-to-life color, no props, no "
    "hands, no text.' "
    "Example: a matte black water bottle on pale stone, warm beige "
    "backdrop, 45-degree angle, soft window light, label sharp, calm "
    "premium listing photo."
)


def main() -> None:
    assert len(LINE.split()) <= 120, len(LINE.split())
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
