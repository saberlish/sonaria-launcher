"""
Spots the ailments that stop natural regen (Bleed, Warden's Rage) in the CoS status row.

The status row is the row of round ailment/buff icons that CoS draws above the ability
bar. Where it sits and how big its icons are both follow from the health bar, which the
screen reader has already found, so no setup is needed: the icon pictures in icons/ were
cut from a game window whose health bar was REF_BAR_W pixels wide, and every grab is
scaled to that size before matching.

Each icon picture is an RGBA PNG. Its alpha is a mask: only the opaque pixels are
compared, so the stack number in the icon's top-right corner (1-100, always changing)
and whatever is behind the round icon are ignored.

Needs only numpy and Pillow (the matching is a masked normalised cross-correlation done
with numpy's FFT).
"""
from __future__ import annotations

import os
from collections import deque

import numpy as np
from PIL import Image

REF_BAR_W = 446          # health bar width (px) in the window the icons were cut from
WORK_SCALE = 0.5         # match at half that size: plenty of detail, 4x less work
# The status row, measured from the health bar's top-left corner, in health bar widths.
# (Reference window: bar 446 px wide; row of 80 px icons centred ~134 px above the bar.)
ROW_UP_TOP = 0.42        # top of the searched strip, this far above the bar's top
ROW_UP_BOTTOM = 0.12     # bottom of the strip
ROW_SIDE = 2.0           # without the game area: this far left of the bar and right of its end
COLOUR_NEAR = 90         # summed RGB difference that counts as "the icon's colour"
THRESH = 0.72            # match score (-1..1) that counts as the icon being there
ON_HITS, OFF_MISSES = 2, 2   # looks in a row needed to switch an ailment on / off

ICON_FILES = {
    "wardens_rage": "wardens_rage.png",
    "bleed": "bleed.png",
}
LABELS = {"wardens_rage": "Warden's Rage", "bleed": "Bleed"}
# Per-icon match score needed, where THRESH isn't strict enough. Bleed's red drops look a
# lot like the other red ailment icons (burn scored 0.80 against bleed.png, real bleed
# 0.97-0.98 at 720p-4K), so bleed needs a higher bar.
THRESHOLDS = {"bleed": 0.88}


def _fast_len(n):
    """Smallest 2^a 3^b 5^c >= n: FFTs of these sizes are much quicker."""
    best = 1 << max(0, (n - 1).bit_length())
    p5 = 1
    while p5 < best:
        p35 = p5
        while p35 < best:
            p = p35
            while p < n:
                p *= 2
            best = min(best, p)
            p35 *= 3
        p5 *= 5
    return best


class _Template:
    def __init__(self, path):
        im = Image.open(path).convert("RGBA")
        w, h = im.size
        sw, sh = max(6, round(w * WORK_SCALE)), max(6, round(h * WORK_SCALE))
        im = im.resize((sw, sh), Image.LANCZOS)
        a = np.asarray(im).astype(np.float64)
        self.mask = (a[..., 3] > 200).astype(np.float64)
        self.n = float(self.mask.sum())
        rgb = a[..., :3]
        # zero-mean over the masked pixels, per channel, and zero outside the mask
        self.t = np.zeros_like(rgb)
        for c in range(3):
            mean = (rgb[..., c] * self.mask).sum() / self.n
            self.t[..., c] = (rgb[..., c] - mean) * self.mask
        self.t_energy = float((self.t ** 2).sum())
        self.h, self.w = sh, sw
        self._ffts = {}
        # Quick pre-check: the icon's own colour (its most vivid pixels). If hardly any
        # pixels of that colour are in the grab, the icon can't be there and the full
        # match is skipped - most looks then cost well under a millisecond.
        px = rgb[self.mask > 0]
        sat = px.max(axis=1) - px.min(axis=1)
        vivid = px[sat >= np.percentile(sat, 80)]
        self.key = vivid.mean(axis=0)
        self.key_need = max(6, int(0.35 * self._near_key(px)))

    def _near_key(self, px):
        return int((np.abs(px - self.key).sum(axis=-1) < COLOUR_NEAR).sum())

    def could_be_in(self, hay):
        return self._near_key(hay.reshape(-1, 3)) >= self.key_need

    def ffts(self, shape):
        """Conjugated FFTs of the mask and the three channels, for this padded size."""
        f = self._ffts.get(shape)
        if f is None:
            if len(self._ffts) > 4:
                self._ffts.clear()
            f = self._ffts[shape] = (np.conj(np.fft.rfft2(self.mask, shape)),
                                     [np.conj(np.fft.rfft2(self.t[..., c], shape)) for c in range(3)])
        return f


class _Hay:
    """One grab, with the FFTs every template needs worked out once."""

    def __init__(self, hay):
        self.H, self.W = hay.shape[:2]
        self.shape = (_fast_len(self.H), _fast_len(self.W))
        self.ch = [np.fft.rfft2(hay[..., c], self.shape) for c in range(3)]
        self.sq = [np.fft.rfft2(hay[..., c] * hay[..., c], self.shape) for c in range(3)]


def match_score(hay, tpl):
    """Best masked NCC of tpl anywhere in hay (an H x W x 3 float array, or a _Hay).
    -1..1 and the (x, y) it was found at; (-1, None) if hay is too small."""
    if not isinstance(hay, _Hay):
        hay = _Hay(hay)
    H, W = hay.H, hay.W
    if H < tpl.h or W < tpl.w or tpl.n < 10 or tpl.t_energy <= 0:
        return -1.0, None
    shape = hay.shape
    fm, ft = tpl.ffts(shape)
    irf = np.fft.irfft2
    num = irf(sum(hay.ch[c] * ft[c] for c in range(3)), shape)
    s1 = [irf(hay.ch[c] * fm, shape) for c in range(3)]
    s2 = irf(sum(hay.sq[c] for c in range(3)) * fm, shape)
    var = s2 - sum(x * x for x in s1) / tpl.n
    vh, vw = H - tpl.h + 1, W - tpl.w + 1
    num, var = num[:vh, :vw], var[:vh, :vw]
    # flat patches (sky, an empty slot) can't be the icon: keep them from dividing by ~0
    var = np.maximum(var, tpl.n * 3 * 25.0)
    score = num / np.sqrt(var * tpl.t_energy)
    i = int(np.argmax(score))
    y, x = divmod(i, vw)
    return float(score[y, x]), (x, y)


class AilmentWatch:
    """Keeps track of which regen-stopping ailments are showing. Not thread-safe:
    call it from the screen reader's thread only."""

    def __init__(self, icon_dir, log=None):
        self.log = log or (lambda msg: None)
        self.templates = {}
        for name, fn in ICON_FILES.items():
            p = os.path.join(icon_dir, fn)
            if os.path.exists(p):
                try:
                    self.templates[name] = _Template(p)
                except Exception as e:      # a broken picture must not stop the timer
                    self.log(f"ailment icon {fn} couldn't be loaded: {e!r}")
        self.on = {n: False for n in self.templates}
        self.hist = {n: deque(maxlen=max(ON_HITS, OFF_MISSES)) for n in self.templates}
        self.scores = {n: 0.0 for n in self.templates}
        self.looks = 0
        # When the current run of hits / misses began. A switch needs a few looks in a row
        # to be sure, so these say when the icon really came or went (to within one look),
        # and the countdown freezes and carries on from those moments, not from when it was sure.
        self.first_hit = {n: None for n in self.templates}
        self.first_miss = {n: None for n in self.templates}
        self.changed_at = None

    @property
    def names(self):
        return sorted(self.templates)

    def active(self):
        return frozenset(n for n, v in self.on.items() if v)

    def region(self, bar, bounds=None):
        """Screen region (mss-style dict) holding the status row, from the health bar's
        (left, top, width, height) on screen. The icons can sit anywhere along the row,
        so it spans the whole width of bounds (the game area) when that is given."""
        x, y, w, _ = bar
        if bounds is not None:
            x0, x1 = bounds["left"], bounds["left"] + bounds["width"]
        else:
            x0 = int(x - ROW_SIDE * w)
            x1 = int(x + w + ROW_SIDE * w)
        y0 = int(y - ROW_UP_TOP * w)
        y1 = int(y - ROW_UP_BOTTOM * w)
        if bounds is not None:
            bx0, by0 = bounds["left"], bounds["top"]
            bx1, by1 = bx0 + bounds["width"], by0 + bounds["height"]
            x0, y0, x1, y1 = max(x0, bx0), max(y0, by0), min(x1, bx1), min(y1, by1)
        if x1 - x0 < 40 or y1 - y0 < 20:
            return None
        return {"left": x0, "top": y0, "width": x1 - x0, "height": y1 - y0}

    def look(self, img, bar_w, now=None):
        """img: H x W x 3 RGB grab of region(); bar_w: the health bar's width on screen;
        now: when the grab was taken. Returns (active set, changed: bool). After a change,
        changed_at is when it really happened (the first look that saw it)."""
        if not self.templates:
            return self.active(), False
        self.looks += 1
        s = REF_BAR_W / float(max(40, bar_w)) * WORK_SCALE
        h, w = img.shape[:2]
        nw, nh = max(8, round(w * s)), max(8, round(h * s))
        hay = np.asarray(Image.fromarray(np.ascontiguousarray(img)).resize((nw, nh), Image.BILINEAR),
                         dtype=np.float32).astype(np.float64)
        before = self.active()
        raw, fft = hay, None
        for name, tpl in self.templates.items():
            if tpl.could_be_in(raw):
                if fft is None:
                    fft = _Hay(raw)
                sc, _ = match_score(fft, tpl)
            else:
                sc = -1.0
            self.scores[name] = sc
            hits = self.hist[name]
            hit = sc >= THRESHOLDS.get(name, THRESH)
            hits.append(hit)
            if hit:
                self.first_miss[name] = None
                if self.first_hit[name] is None:
                    self.first_hit[name] = now
            else:
                self.first_hit[name] = None
                if self.first_miss[name] is None:
                    self.first_miss[name] = now
            if not self.on[name] and len(hits) >= ON_HITS and all(list(hits)[-ON_HITS:]):
                self.on[name] = True
                self.log(f"{LABELS.get(name, name)} showing (match {sc:.2f})")
            elif self.on[name] and len(hits) >= OFF_MISSES and not any(list(hits)[-OFF_MISSES:]):
                self.on[name] = False
                self.log(f"{LABELS.get(name, name)} gone (match {sc:.2f})")
        after = self.active()
        if after != before and now is not None:
            if len(after) > len(before):        # one came: frozen from its first sighting
                self.changed_at = min(self.first_hit[n] or now for n in after - before)
            else:                               # one went: from the first look it was missing
                self.changed_at = max(self.first_miss[n] or now for n in before - after)
        return after, after != before

    def reset(self):
        for n in self.templates:
            self.on[n] = False
            self.hist[n].clear()
