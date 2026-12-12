TickTracker, packaged as a module for KoStrap. The launcher downloads this file itself and checks it against a SHA-256 built into the launcher, so there is nothing to install by hand.

Red for Bleed, blue for Warden's Rage (4.6.0). The two regen-stopping ailments no longer share the grey freeze:
- Bleed: the countdown stops on its number and turns red, then carries on from that same number once Bleed is gone
- Warden's Rage: the countdown turns blue and keeps counting. If it reaches 0 while Rage is on it holds 0 (the tick waits for Rage), and the moment Rage ends counts as that tick, so it starts again from 15. Rage ending before 0 just turns it back to normal, counting on
- both at once: Bleed wins (red). Rage ending while Bleed still shows changes nothing; when Bleed goes it carries on from the red number
- spotting the icons is unchanged from 4.5.1 (anywhere along the status row, any game size, the number on the icon ignored)
