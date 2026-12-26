"""Mayo-Parmesan Crust, Rack Rest -- one line, one perfect grilled cheese.

Why this exact sentence, ingredient by ingredient:

Potato bread first. Its crumb is soft, fine and faintly sweet, so the
sandwich compresses into a thin, crisp shell instead of a bready slab.
Thick sourdough makes you chew through the bread to reach the cheese;
potato bread gets out of the way and lets the melt be the main event,
while its sugars help the outside colour evenly.

The fat is mayonnaise flecked with parmesan, spread on the outer faces.
Cold butter tears soft bread and pools in patches, but mayo paints on
thin and complete, right into the corners, and browns more forgivingly
over a long, low cook. The parmesan is the crust's seasoning: those
tiny gratings fry into lacy, salty, frico-style freckles, so the
surface crunches in two registers at once -- toasted bread below,
cheese crisp above.

The filling blends American with pepper jack, grated rather than
sliced, and carried all the way to the edges. American is there for
engineering: its emulsifying salts keep the melt glossy and unified
instead of splitting into grease and curds. Pepper jack is there for
flavour, a gentle chilli warmth against the milky cheese. Grating
means the shreds slump and fuse quickly and evenly, sealing the
perimeter so no bite is just dry bread and no corner stays cold.

Cast iron on low for four minutes, one flip. Low heat is the whole
discipline of grilled cheese: the centre needs time to go fully molten
before the crust passes golden into bitter, and cast iron holds a
steady temperature when the cool sandwich lands. Flipping once protects
the crust that has just set; every extra flip risks tearing it and
squeezing the cheese out of the seams.

Finally, the trick worth remembering: rest it on a rack, not a plate.
A hot sandwich on a plate steams its own underside soggy in under a
minute. On a rack, that steam escapes from below, both faces stay
audibly crisp, and the cheese settles from runny to a proper pull.

This program does the smallest possible job with the standard library:
it writes that one sentence, unchanged, to entry.txt in the directory
named by the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os

ENTRY = (
    "Potato bread, mayo-parmesan crust, American plus pepper jack "
    "grated to the edges, cast iron on low 4 minutes, flip once, "
    "rest on a rack so it stays crisp."
)


def main() -> None:
    # Gate check, kept in the program itself: one line, 1 to 200
    # characters, or the entry is never judged at all.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be one line of 1-200 chars, got {len(ENTRY)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
