"""
Checks the Bleed / Warden's Rage spotting against a real piece of the game.

    python Modules/TickTracker/tests/test_ailments.py        (needs numpy and Pillow)

status_row_bleed_1440p.png is the bottom middle of a 2560x1440 game: the health bar and,
above it, three red ailment icons - an unrelated one, burn, and bleed (right-most).
The test blanks icons out, resizes the picture to other game sizes and misjudges the
game's size by up to 8% either way, and checks that bleed is found exactly when it is
there, that burn and the others never pass for it, and that nothing passes for Rage.
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "files", "TickTracker", "app")
sys.path.insert(0, APP)
import ttailment as A      # noqa: E402
import ttcore              # noqa: E402

ICONS = os.path.join(APP, "icons")
SLOTS = {"other": 465, "burn": 552, "bleed": 637}      # left edge of each icon in the picture
SLOT_W, ROW = 90, (45, 145)                            # icon slot width; rows the icons span
EMPTY = 740                                            # a stretch of the row with no icon


def picture(keep):
    im = np.asarray(Image.open(os.path.join(HERE, "status_row_bleed_1440p.png")).convert("RGB")).copy()
    blank = im[ROW[0]:ROW[1], EMPTY:EMPTY + SLOT_W].copy()
    for name, x in SLOTS.items():
        if name not in keep:
            im[ROW[0]:ROW[1], x:x + SLOT_W] = blank
    return Image.fromarray(im)


def look(img, misjudge=1.0):
    im = np.asarray(img)
    y0, y1, x0, x1 = ttcore.locate_bar(im)
    bar = (x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    w = A.AilmentWatch(ICONS)
    reg = w.region(bar, {"left": 0, "top": 0, "width": im.shape[1], "height": im.shape[0]})
    grab = im[reg["top"]:reg["top"] + reg["height"], reg["left"]:reg["left"] + reg["width"]]
    for i in range(max(A.ON_HITS, A.OFF_MISSES)):
        active, _ = w.look(grab, bar[2] * misjudge, float(i))
    return active, w


def main():
    bad = 0
    cases = [("other", "burn", "bleed"), ("bleed",), ("burn", "bleed"), ("burn",), ("other",), ("other", "burn"), ()]
    for keep in cases:
        for scale in (1.0, 0.75, 0.5, 1.5):            # 1440p, 1080p, 720p, 4K
            img = picture(keep)
            if scale != 1.0:
                img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
            for misjudge in (0.92, 0.96, 1.0, 1.04, 1.08):
                active, w = look(img, misjudge)
                want = {"bleed"} if "bleed" in keep else set()
                if set(active) != want:
                    bad += 1
                    print(f"WRONG  icons {keep or 'none'}  x{scale}  size misjudged x{misjudge}: "
                          f"saw {sorted(active) or 'nothing'}  (bleed match {w.scores['bleed']:.2f}, "
                          f"shape {w.shapes['bleed']})")
    # the icon can sit anywhere along the row
    im = np.asarray(picture(()).copy()).copy()
    src = np.asarray(picture(("bleed",)))
    im[ROW[0]:ROW[1], 60:60 + SLOT_W] = src[ROW[0]:ROW[1], SLOTS["bleed"]:SLOTS["bleed"] + SLOT_W]
    active, w = look(Image.fromarray(im))
    if set(active) != {"bleed"}:
        bad += 1
        print("WRONG  bleed moved along the row wasn't found")
    print("all good" if not bad else f"{bad} wrong")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
