"""
Checks what the badge shows through Bleed and Warden's Rage (4.6.0).

    python Modules/TickTracker/tests/test_bleed_rage.py        (needs numpy and Pillow)

A made-up fight on the real clock: natural ticks every 15s, heals fed to the clock the way
the screen reader would, and the status row's icons switched on and off by hand. Each case
checks the number and colour the badge shows, second by second where it matters:
  Bleed - frozen on its number in red, carries on from it after; wins when both show
  Rage  - blue, keeps counting, holds 0 past the tick; Rage ending then = the tick (15s on);
          Rage ending before 0 just carries on; Rage ending under Bleed changes nothing
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "files", "TickTracker", "app"))
import ticktracker as T     # noqa: E402

T.log = lambda *a, **k: None        # no run.log written next to the app

STEP = 0.05                 # the reader looks 20 times a second
P = 15.0


class Icons:
    """Stands in for the status-row watch: says which icons show, and since when."""

    def __init__(self):
        self.on = frozenset()
        self.changed_at = None

    def active(self):
        return self.on

    def set(self, t, *names):
        if frozenset(names) != self.on:
            self.on, self.changed_at = frozenset(names), t


class Fight:
    """The reader's clock loop with a made-up health bar. Natural ticks land on `ticks`
    (a sorted list of times) unless a regen-stopping ailment shows then."""

    def __init__(self):
        self.r = T.Reader({})
        self.r.ail = self.icons = Icons()
        self.r.state = "locked"
        self.t = 0.0
        self.fill = 0.5
        self.ticks = []

    def heal(self, t):
        m = self.r.model
        m.on_rise(t, 0.02, self.fill, self.fill + 0.02)
        self.fill += 0.02

    def run_to(self, end):
        r, m = self.r, self.r.model
        while self.t < end - 1e-9:
            self.t = round(self.t + STEP, 6)
            now = self.t
            while self.ticks and self.ticks[0] <= now:
                tk = self.ticks.pop(0)
                if not ({"bleed", "wardens_rage"} & self.icons.on):
                    self.heal(tk)
            if r._pause_check(now):
                continue
            m.on_sample(now, self.fill)
            r.state = "locked" if m.best is not None else "searching"

    def shown(self):
        st, left, _ = self.r._shown(self.t)
        if st in ("nobar", "searching") or left is None:
            return "icon", st
        return max(0, math.ceil(left - 0.05)), st


def setup():
    """Three ticks at 0, 15, 30 so the rhythm is well backed; then ticks every 15s."""
    f = Fight()
    for k in range(3):
        f.ticks.append(k * P)
    f.run_to(31.0)
    f.ticks = [k * P for k in range(3, 40)]
    return f


bad = 0


def check(f, want, what):
    global bad
    got = f.shown()
    if got != want:
        bad += 1
        print(f"WRONG  {what} at t={f.t:.2f}: shows {got}, wanted {want}")


def case_rage_hits_zero():
    f = setup()
    f.run_to(35.0)                        # 10 left
    check(f, (10, "locked"), "before Rage")
    f.icons.set(35.0, "wardens_rage")
    f.run_to(35.1)
    check(f, (10, "rage"), "Rage starts")
    f.run_to(39.0)
    check(f, (6, "rage"), "Rage counting")
    f.run_to(45.0)
    check(f, (0, "rage"), "Rage reaches the tick")
    f.run_to(62.0)                        # held well past the next beat too
    check(f, (0, "rage"), "Rage holds 0")
    f.icons.set(62.0, ())
    f.run_to(62.1)
    check(f, (15, "locked"), "Rage ends after 0 -> 15")
    f.ticks = [62.0 + k * P for k in range(1, 10)]     # the game's ticks from Rage's end on
    f.run_to(66.0)
    check(f, (11, "locked"), "counting from Rage's end")
    f.run_to(77.2)
    check(f, (15, "locked"), "the first tick after Rage")
    f.run_to(80.0)
    check(f, (12, "locked"), "still on the new rhythm")


def case_rage_ends_early():
    f = setup()
    f.run_to(35.0)
    f.icons.set(35.0, "wardens_rage")
    f.run_to(39.0)
    check(f, (6, "rage"), "Rage counting")
    f.icons.set(39.0, ())
    f.run_to(39.1)
    check(f, (6, "locked"), "Rage ends early -> pink, same number")
    f.run_to(45.2)
    check(f, (15, "locked"), "the old rhythm's tick")


def case_bleed():
    f = setup()
    f.run_to(36.0)                        # 9 left
    f.icons.set(36.0, "bleed")
    f.run_to(36.1)
    check(f, (9, "bleed"), "Bleed starts")
    f.run_to(50.0)
    check(f, (9, "bleed"), "Bleed holds its number")
    f.icons.set(50.0, ())
    f.ticks = [59.0 + k * P for k in range(10)]   # the rhythm moved on by the 14s of Bleed
    f.run_to(50.1)
    check(f, (9, "locked"), "Bleed ends -> carries on from 9")
    f.run_to(55.0)
    check(f, (4, "locked"), "counting after Bleed")
    f.run_to(59.2)
    check(f, (15, "locked"), "the shifted tick")


def case_both_bleed_wins():
    f = setup()
    f.run_to(36.0)
    f.icons.set(36.0, "bleed", "wardens_rage")
    f.run_to(40.0)
    check(f, (9, "bleed"), "Bleed and Rage together -> red")


def case_bleed_during_rage_then_rage_goes_on():
    f = setup()
    f.run_to(35.0)
    f.icons.set(35.0, "wardens_rage")
    f.run_to(39.0)                        # blue 6
    f.icons.set(39.0, "wardens_rage", "bleed")
    f.run_to(39.1)
    check(f, (6, "bleed"), "Bleed comes during Rage -> red 6")
    f.run_to(45.0)
    check(f, (6, "bleed"), "red holds")
    f.icons.set(45.0, "wardens_rage")
    f.run_to(45.1)
    check(f, (6, "rage"), "Bleed goes, Rage stays -> blue 6")
    f.run_to(53.0)
    check(f, (0, "rage"), "blue reaches 0")
    f.icons.set(53.0, ())
    f.run_to(53.1)
    check(f, (15, "locked"), "Rage ends after 0 -> 15")


def case_rage_ends_under_bleed():
    f = setup()
    f.run_to(35.0)
    f.icons.set(35.0, "wardens_rage")
    f.run_to(47.0)                        # blue, holding 0 (the tick was at 45)
    check(f, (0, "rage"), "Rage holding 0")
    f.icons.set(47.0, "wardens_rage", "bleed")
    f.run_to(48.0)
    check(f, (0, "bleed"), "Bleed comes -> red 0")
    f.icons.set(48.0, "bleed")            # Rage ends under Bleed: nothing changes
    f.run_to(52.0)
    check(f, (0, "bleed"), "Rage ends under Bleed -> still red 0")
    f.icons.set(52.0, ())
    f.run_to(52.1)
    check(f, (15, "locked"), "Bleed ends -> carries on from 0 (15)")


def case_rage_ends_under_bleed_with_time_left():
    f = setup()
    f.run_to(35.0)
    f.icons.set(35.0, "wardens_rage")
    f.run_to(38.0)                        # blue 7
    f.icons.set(38.0, "wardens_rage", "bleed")
    f.run_to(39.0)
    f.icons.set(39.0, "bleed")
    f.run_to(44.0)
    check(f, (7, "bleed"), "red 7 after Rage went under it")
    f.icons.set(44.0, ())
    f.run_to(44.1)
    check(f, (7, "locked"), "Bleed ends -> pink 7")


def case_no_rhythm_yet():
    f = Fight()
    f.icons.set(1.0, "wardens_rage")
    f.run_to(3.0)
    check(f, ("icon", "searching"), "Rage before any tick -> heart icon")
    f.icons.set(3.0, ())
    f.ticks = [4.0, 19.0]
    f.run_to(5.0)
    check(f, (14, "locked"), "counting once a tick is seen")


def case_badge_colours():
    global bad
    for st, col in (("bleed", T.C.BLEED_RED), ("rage", T.RAGE_BLUE), ("locked", T.HEART_CORAL)):
        if T.badge_colour(st) != col:
            bad += 1
            print(f"WRONG  colour for {st}: {T.badge_colour(st)}")
        T.render_badge(98, "7", st, T.badge_colour(st), "", False)    # draws without error


def main():
    for case in (case_rage_hits_zero, case_rage_ends_early, case_bleed, case_both_bleed_wins,
                 case_bleed_during_rage_then_rage_goes_on, case_rage_ends_under_bleed,
                 case_rage_ends_under_bleed_with_time_left, case_no_rhythm_yet, case_badge_colours):
        case()
    print("all good" if not bad else f"{bad} wrong")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
