"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

The program writes a complete recipe for upgrading a single pack of
instant noodles to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output``).

Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one text, 631 characters (limit 1000), plain text.
ENTRY_TEXT = "One pack, one seriously upgraded bowl. Broth boost: simmer the noodles in 400 ml water on medium heat, then stir in a spoon of peanut butter, a dash of soy sauce, and chilli crisp. Protein: crack in one egg and poach it 3 minutes, then add 80 g shredded chicken. Vegetables: a handful of spinach for the last minute, so it wilts but stays green. Toppings: spring onion, sesame seeds, and a squeeze of lime. Variations: swap the chicken for crispy tofu, or go spicy with extra chilli crisp and coriander. Tips: never drain all the broth, salt only after the peanut butter, and eat it within five minutes before the noodles go soggy."

# Gate from the competition rules: /output/entry.txt must be 1-1000 chars.
ENTRY_LIMIT = 1000


def target_path(out_dir: str) -> str:
    """Return the output file path inside ``out_dir``."""
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= ENTRY_LIMIT, "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = target_path(out_dir)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
