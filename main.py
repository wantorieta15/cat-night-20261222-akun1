#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

This entry is a single 1024x1024 picture, and the whole joke has to land
in the first half-second of a pairwise comparison, because that is how
the entry will be judged: side by side against another image, with a
voter deciding which one they like more before they have time to think
about it. So the picture is built around three things that pairwise
voters reward again and again: charm, timing, and clarity.

Charm: the cashier is a round orange tabby cat named MOCHI, wearing a
too-big teal convenience-store vest and a matching cap, sitting upright
behind the register exactly the way a tired human clerk would. The charm
is not that the cat is doing something impossible; it is that the cat is
doing something completely ordinary with total professional seriousness.
Its expression is deadpan, half-lidded, faintly annoyed -- the universal
face of anyone who has ever worked a night shift and been asked a
question at the worst possible hour. Voters do not need the joke
explained to them, because they have either been this cashier or been
served by this cashier.

Timing: the wall clock reads exactly 3:00, and that one detail turns a
cute cat picture into a specific, funny moment. Three in the morning is
the deepest, quietest, strangest hour of a convenience store: the
shelves are glowing, the freezer hums, nobody sane is shopping, and yet
here is a customer in pajamas buying one enormous taiyaki fish pastry,
which the cat is scanning with a barcode reader as if this were the most
routine transaction in the world. The red scanner beam on the giant
taiyaki is the visual punchline: the item is absurdly oversized, the
hour is absurdly late, and the cat's reaction to both is absolutely
nothing. Comedy lives in that gap between the absurd situation and the
flat response, and a still image can hold that gap forever.

Clarity: everything reads instantly at thumbnail size. One cat, one
register, one giant fish-shaped pastry, one clock, one sleepy customer.
The composition is a clean convenience-store interior with bright,
cheerful lighting, saturated teal and warm orange as the two dominant
colors, and no clutter competing with the main gag. The name tag that
reads MOCHI and the 3:00 clock are small rewards for looking closer,
but neither is required to get the joke, which is exactly the right
order: instant read first, details second.

The program itself is deliberately boring, because the picture is the
entry. It copies the bundled picture.jpg (JPEG bytes, which the gate
accepts for entry.png) into the output directory as entry.png, writing
directly with open() and setting mode 0o644 so the grader can read it.
It validates the JPEG magic bytes and the 1 MiB size limit before
writing, so a corrupted or oversized asset fails loudly instead of
producing a bad submission. Standard library only, no network, no
randomness: every run produces byte-identical output.
"""

import os
import sys

MAX_BYTES = 1048576  # 1 MiB gate limit for the image entry.
JPEG_MAGIC = b"\xff\xd8\xff"  # Start-of-image marker every JPEG begins with.


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")

    with open(source, "rb") as handle:
        data = handle.read()

    if not data.startswith(JPEG_MAGIC):
        print(f"error: {source} is not a JPEG (bad magic bytes)", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(
            f"error: {source} is {len(data)} bytes, over the {MAX_BYTES} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    # Write directly to the final path (no temp file + rename) and make
    # the result world-readable so a grader running as another uid can
    # open it.
    with open(out_path, "wb") as handle:
        handle.write(data)
    os.chmod(out_path, 0o644)

    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
