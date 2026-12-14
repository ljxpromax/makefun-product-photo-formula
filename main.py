import os

FORMULA = (
    "Formula: 'Studio product photo of [product] on [surface], "
    "[background color] seamless backdrop, softbox light from upper left, "
    "45-degree hero angle, 85mm lens, f/8, crisp reflections, no props, "
    "no text, e-commerce listing style.'"
)
EXAMPLE = (
    "Example: 'Studio product photo of a matte black water bottle on wet "
    "slate, pale grey seamless backdrop, softbox light from upper left, "
    "45-degree hero angle, 85mm lens, f/8, crisp reflections, no props, "
    "no text, e-commerce listing style.'"
)


def main():
    entry = FORMULA + " " + EXAMPLE
    words = entry.split()
    if not 1 <= len(words) <= 120:
        raise ValueError("entry must be 1 to 120 words")
    for slot in ("[product]", "[surface]", "[background color]"):
        if slot not in entry:
            raise ValueError(f"formula slot missing: {slot}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
