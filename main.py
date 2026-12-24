"""One Egg, One Seriously Upgraded Breakfast - make.fun entry.

Writes a single plain-text line (under 180 characters) to /output/entry.txt.
The trick: fry the egg in chili crisp so one spoonful delivers crisp
texture, garlicky heat, and a sauce for toast all at once.
"""
import os

LINE = (
    "One egg, fried in chili crisp till the whites shatter-crisp and yolk "
    "stays jammy; spoon the garlicky oil over, mop it up with toast. "
    "Spicy, crunchy, rich, done in three minutes."
)


def main() -> None:
    assert 1 <= len(LINE) < 180, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
