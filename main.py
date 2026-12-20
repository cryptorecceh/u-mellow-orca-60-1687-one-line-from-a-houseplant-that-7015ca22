"""One Line From a Houseplant That Has Given Up.

The plant does not plead, threaten, or deliver a thirst
complaint, because the whole field sends those. It keeps a
calendar instead. Each month is one concrete thing only a
houseplant endures, in the order it happened: turned so its
brown side faces the wall, the blinds shut against its
light, a new fern given its window. By August the plant
acts on the record and stops making leaves. September is
the punch and the surrender in one move: the plant hands
back the pot itself, the last thing it was still holding.
Five months, one escalating arc, deadpan throughout, and
the owner is accused by the dates rather than by an insult.

Revision note, from the pairwise duels. A first draft had
the plant rotated for guests, green side out and brown side
to the wall, quitting on both sides in March; it beat a
low-maintenance label line, a minimalist-leaf line, and a
barefoot leaf-drop line, but split against strong field
mocks about soil coming out in one piece and brown leaves
called seasonal. Punchier rewrites of it lost, sounding
confrontational rather than resigned. This calendar line
was the revision that then beat all four strong mocks --
soil in one piece, seasonal brown leaves, the swiped
watering reminder with the new fern, and the watered
plastic plant -- in both orders under both independent
internal judges, so it is the entry. The external judge
model could not be run for free that day, which is noted
in the submission record.

The program writes exactly that one line to
/output/entry.txt, where the grader reads it.
MAKEFUN_OUTPUT_DIR overrides the directory for local
testing. Pure Python standard library only.
"""

import os
import sys

# The entry line: one line, inside the 1-160 character gate.
TEXT = (
    "May: you turned my brown side to the wall. June: blinds "
    "shut. July: the fern got my window. August: I stopped "
    "making leaves. September can have the pot."
)


def entry_text():
    """Return the houseplant line, guarded against stray space."""
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        text = entry_text()
        assert text.startswith("May:")
        assert text.endswith("have the pot.")
        print("check ok: %d chars, one line" % len(text))
    else:
        main()
