TickTracker, packaged as a module for KoStrap. The launcher downloads this file itself and checks it against a SHA-256 built into the launcher, so there is nothing to install by hand.

Freezes on Bleed (4.5.1). Bleed now freezes the countdown the same way Warden's Rage does (4.5.0): while either icon shows in the status row (the row of round ailment icons above the ability bar) the countdown stops on the number it was showing and turns grey, then carries on from that same number once it's gone.
- it finds the icons itself, anywhere along the row, at any game size; there is nothing to set up and no setting to switch it off
- the number on the icon (bleed amount, Rage stacks) is ignored
- bleed needs a closer match than Rage, so burn and the other red ailment icons don't set it off (tested at 720p, 1080p, 1440p and 4K)
