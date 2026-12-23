"""Write the one-line entry for u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27 to /output/entry.txt."""
import os

ENTRY = 'Toast soft sesame bun; smash 45g beef thin, salt, sear 60s/side, melt American cheese, top with 2 pickles, 1 tsp diced onion, ketchup, mustard; close.'


def main() -> None:
    # Gate check (finisher review): one line, 1-160 characters, no quotes.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and '"' not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Finisher review: re-read and confirm the entry landed intact.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
