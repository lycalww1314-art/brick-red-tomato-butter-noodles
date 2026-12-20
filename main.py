"""Write the one-sentence noodle upgrade to the output file."""

import os

LINE = (
    "Sizzle a spoonful of tomato paste in butter until brick-red and "
    "sweet-smelling, then whisk in the broth so every strand turns "
    "glossy in a tangy, silky, slow-simmered sauce."
)


def main() -> None:
    # The gate takes one sentence of 1-180 characters; fail loudly
    # rather than write an entry that would never be judged.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
