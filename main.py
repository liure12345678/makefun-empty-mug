"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes one text message to /output/entry.txt for the make.fun
judged-artifact harness. Falls back to ./output/entry.txt when
/output is not writable (local runs).

The voice: not a generic begging mug, but your own chipped blue mug
keeping score. It has watched you refill Dan's twice and water a
plastic plant, and it holds one piece of leverage — what you
whispered to the printer. Relationship, guilt, and a small secret
threat, ending in a two-word demand: Coffee. Now.
"""
import os

TEXT = (
    "3:00 PM. It's your chipped blue mug. You've refilled Dan's twice "
    "and watered a plastic plant. I know what you whispered to the "
    "printer. Coffee. Now."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, "entry.txt")
            with open(dst, "w", encoding="utf-8") as f:
                f.write(TEXT)
            print(f"wrote {dst} ({len(TEXT)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
