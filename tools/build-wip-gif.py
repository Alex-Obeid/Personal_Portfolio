#!/usr/bin/env python3
"""Recolour the under-construction animation to greys.

    python tools/build-wip-gif.py

Source is icons/construction.gif, as supplied: a 400px, 68-frame toolbox in
orange, yellow, navy and white. Output is images/under-construction.gif, the
same animation in a grey ramp, which the .is-wip project card shows in place
of a photograph. Grey rather than the brand colours on purpose: a vermillion
toolbox pulled far more attention than a card marked "not built yet" wants.

**The ground is opaque, and that is forced.** The hammer head is pure white
and touches the white background with no outline between them, so the two are
one connected region: flood-filling the background from the corners runs
straight into the head and deletes it. White therefore stays a colour rather
than becoming transparency, and the animation carries its own `--paper`
ground; `.is-wip .brick-visual` is set to `--paper` so the rectangle is
invisible, which is also why that card cannot take an ink or vermillion
colour class.

That same flood fill is what removes the box's two white pockets. They are
white like the background, but *enclosed* by the box rather than connected to
the outside, so whatever the fill does not reach is a pocket and gets painted
as box.

The source separates the box's shaded left edge from its face by a couple of
levels of red alone (234,44,0 against 242,76,0), which survives as the one
step darker in the ramp. Warm colours are split by channel rather than hue:
the lid is the one with a high green, the box and its shadow have no blue at
all, and the hammer handle is what is left.

The output is scaled down too: it renders at most ~124px, so 400px is wasted
bytes. 160px keeps it sharp on a 2x screen.
"""

import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'icons' / 'construction.gif'
DEST = ROOT / 'images' / 'under-construction.gif'

SIZE = 160

# A ramp off --paper, kept faintly warm so it sits on cream without going blue.
PAPER = (240, 235, 225)     # 0  ground, and the hammer head's white
SHADING = (205, 201, 194)   # 1  the lavender that models the head
LID = (190, 187, 180)       # 2
BOX = (160, 157, 150)       # 3  face of the box, and the filled-in pockets
HANDLE = (150, 147, 140)    # 4
SHADOW = (130, 127, 121)    # 5  the box's shaded left edge, one step darker
TOOLS = (74, 72, 68)        # 6  wrench and hammer head outline

PALETTE = [c for tone in (PAPER, SHADING, LID, BOX, HANDLE, SHADOW, TOOLS) for c in tone]
I_PAPER, I_BOX = 0, 3


def classify(rgb):
    r, g, b = rgb[..., 0].astype(int), rgb[..., 1].astype(int), rgb[..., 2].astype(int)
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    lum = 0.299 * r + 0.587 * g + 0.114 * b

    out = np.full(r.shape, 1, np.uint8)                 # default: the shading tone
    out[lum > 245] = I_PAPER

    warm = (sat > 0.30) & (r >= g) & (g >= b)
    out[warm & (g > 150)] = 2                           # lid
    out[warm & (g <= 150) & (b >= 12)] = 4              # hammer handle
    out[warm & (g <= 150) & (b < 12)] = I_BOX           # box face
    out[warm & (g <= 150) & (b < 12) & (lum < 105)] = 5  # its shaded edge

    # Only the neutral darks are tools. Without the ~warm guard this also
    # swallows the box's shaded edge (234,44,0) and the hammer handle, both of
    # which are warm but dark, and the box loses the very step it was asked for.
    out[(lum < 110) & ~warm] = 6                        # the navy tools
    return out


def outside(rgb):
    """Light pixels reachable from the corners: the ground, not the box pockets.

    The threshold is loose on purpose. A pocket's pure white gets caught at any
    setting, but the anti-aliased ring around it lands near (248,165,128),
    which reads as warm-and-light and would otherwise be painted as lid --
    leaving the pocket's outline behind after its middle was filled in. Taking
    everything above 100 pulls that ring in too, and nothing leaks: the box
    face has no blue at all, so it still walls the pockets off from outside.
    """
    white = rgb.min(axis=2) > 100
    h, w = white.shape
    seen = np.zeros((h, w), bool)
    q = deque()
    for y, x in ((0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1)):
        if white[y, x] and not seen[y, x]:
            seen[y, x] = True
            q.append((y, x))
    while q:
        y, x = q.popleft()
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < h and 0 <= nx < w and white[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((ny, nx))
    return white, seen


def main():
    if not SRC.exists():
        sys.exit(f'missing source: {SRC.relative_to(ROOT)}')

    im = Image.open(SRC)
    n = getattr(im, 'n_frames', 1)
    duration = im.info.get('duration', 30)

    frames = []
    for i in range(n):
        im.seek(i)
        rgb = np.array(im.convert('RGB').resize((SIZE, SIZE), Image.LANCZOS))
        idx = classify(rgb)
        white, reachable = outside(rgb)
        pocket = white & ~reachable
        # Grow the patch by two pixels into neighbouring light tones only. The
        # pocket meets the lid along a blended edge that reads as lid, and
        # filling the middle alone leaves that outline drawn on the box face.
        # Restricting the growth to the light tones and the shadow step keeps
        # it off the tools and the handle, which also touch the box.
        grown = pocket.copy()
        for _ in range(2):
            g = grown.copy()
            g[1:, :] |= grown[:-1, :]
            g[:-1, :] |= grown[1:, :]
            g[:, 1:] |= grown[:, :-1]
            g[:, :-1] |= grown[:, 1:]
            grown = g
        idx[pocket | (grown & np.isin(idx, (1, 2, 5)))] = I_BOX
        f = Image.fromarray(idx, 'P')
        f.putpalette(PALETTE)
        frames.append(f)

    frames[0].save(
        DEST, save_all=True, append_images=frames[1:],
        duration=duration, loop=0, disposal=1, optimize=True,
    )
    print(f'  images/{DEST.name}  {n} frames  {SIZE}px  {DEST.stat().st_size / 1024:.0f} KB')


if __name__ == '__main__':
    main()
