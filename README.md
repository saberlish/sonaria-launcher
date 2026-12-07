# KoStrap

A PvP-focused Roblox launcher for Creatures of Sonaria, by Sonaria Software. Formerly called Sonaria Software Launcher: updating from 3.4.x moves your install, settings and shortcuts over to KoStrap by itself.

- **Launch Creatures of Sonaria** or the **Trade Realm** in one click, or rejoin the server you were last in.
- **Copy current server link.** While you're in a public CoS server, open the launcher and copy a link to that server. Anyone who clicks it joins you, which makes it easy to ask for help in #find-a-fight.
- **TickTracker built in.** The natural heal tick countdown starts when you join CoS and closes when you leave. Nothing extra to install.
- **Damage Counter.** A panel drawn like the game's own currency panels that adds up the damage you deal in the current fight. It only counts while the combat timer is up and goes back to 0 when the fight ends. It starts when you join CoS and closes when you leave.
- **Combat alert.** If a fight starts while you are tabbed out, the TickTracker badge shows an alert icon with a pulsing glow until you click back into the game, and a connected controller buzzes.
- **Frame rate limit.** Sets Roblox's maximum frame rate for you before it starts.
- **FPS boost.** One switch for the speed-ups Roblox still allows launchers to set.
- **The usual launcher extras:** mods (cursor, sounds, fonts), Discord Rich Presence, server details, custom loading styles.

Free for everyone. Windows 10 and 11 only. [Code signing policy](CODE_SIGNING_POLICY.md) · [Privacy policy](PRIVACY.md)

**[Download the latest version](https://github.com/saberlish/sonaria-launcher/releases/latest)**

## Download and install

1. Get the latest `KoStrap-….exe` from the [latest release](https://github.com/saberlish/sonaria-launcher/releases/latest) on the Releases page. That page is the only official download.
2. Run it. If Windows SmartScreen warns that the file is unknown, choose **More info**, then **Run anyway**. Releases are being moved over to code signing (see the [code signing policy](CODE_SIGNING_POLICY.md)); a signed release shows **SignPath Foundation** as the publisher.
3. Follow the installer. It needs Microsoft's .NET 6 Desktop Runtime and will offer to get it if it is missing.

Installing makes this your Roblox launcher, so pressing Play on the Roblox website opens it too. To go back to normal Roblox, uninstall it from Windows Settings.

Each release lists the SHA-256 of its executable, and includes it as a `.sha256` file, so you can check your download.

## Is it safe?

The launcher only starts Roblox and works with Roblox's own local files: its settings, its logs and its mod folder. It never reads, writes or injects into the Roblox game process.

- **TickTracker** only looks. It reads your health bar off the screen, like you do. For the combat alert, while you are tabbed out it asks Windows for a picture of the Roblox window, the same way OBS window capture and Discord screen share do, and looks for the game's combat timer in it. It never reads the game's memory, never presses keys or clicks for you, and the pictures stay on your PC.
- **The Damage Counter** only looks too. While you are in Creatures of Sonaria and Roblox is the window in front, it reads the game area off the screen like a screenshot, finds the red damage numbers you deal and reads them. While you are tabbed out it pauses. It never reads the game's memory, never presses keys or clicks for you, and the pictures stay on your PC.
- **Engine settings** can only be the ones on Roblox's official allowlist. Roblox ignores everything else.
- **The kill leaderboard** sends your Roblox user ID and the time of each kill to the Sonaria Software kill service, and nothing else. You can switch it off in the installer or under Settings > Creatures of Sonaria.
- **Nothing else about you is collected.** There is no analytics or crash reporting. The only other things that use the internet are downloading Roblox, checking this repository for updates, tools and notices, Discord status (it goes only to the Discord app on your own PC and can be switched off), and server details if you turn that on. The [privacy policy](PRIVACY.md) has the full list.

## Updates

When a new version is released the launcher asks before installing it. If you say no, it won't ask again until the next version. An update is only run if it matches the SHA-256 published with the release.

## Troubleshooting

**Roblox will not download or install.** Check your internet connection, then check that your antivirus or firewall is not blocking the launcher. Try again after a restart. If it still fails, uninstall the launcher, reinstall it and launch again.

**Roblox fails to launch or closes straight away.** Turn FPS boost off and set the frame rate limit to 240 or lower under Settings > Performance, then try again. Roblox does not officially support frame rates above 240. If that does not help, remove any mods (Settings > Launcher > Advanced > open the mods folder) and try again.

**TickTracker does not appear.** It is downloaded the first time you join Creatures of Sonaria, which needs an internet connection and can take a moment. Check that it is switched on under Settings > Creatures of Sonaria. If its badge shows a heart instead of a number while your health bar is on screen, right-click the badge and choose Save debug report.

**Discord is not showing what you are playing.** Rich Presence needs activity tracking switched on, and the Discord desktop app installed and running. In Discord, check that sharing your activity is enabled in its privacy settings.

**Something else.** Send the newest file from `%LOCALAPPDATA%\KoStrap\Logs` to the bug-reports channel in the Kosers of Sonaria Discord.

## Settings notes

### Engine settings

- **Frame rate limit** writes Roblox's own Maximum Frame Rate setting each time Roblox starts. Roblox's menu goes up to 240. The 320 option is above what Roblox supports, and Roblox says the game can become unstable there.
- **FPS boost** turns anti-aliasing off and sets textures to their lowest quality. It is the same as choosing those two presets yourself further down the page.
- **Exclusive fullscreen.** Pressing Alt+Enter puts Roblox into Direct3D exclusive fullscreen, which can lower input delay. Other windows, including the TickTracker badge, may not show on top of it. Use Roblox's normal fullscreen (F11) if the badge disappears.

### Integrations

- **TickTracker** can be switched off, or kept open whenever Roblox is running instead of only in Creatures of Sonaria. Right-click its badge to switch the combat alert off or to test it. The alert only goes off for a fight that starts while another window is in front of Roblox, and it cannot see a minimised game.
- **Activity tracking** lets the launcher know which game you are in by reading Roblox's log file. TickTracker's "only in CoS" option, Rejoin last server and Discord Rich Presence depend on it.
- **Don't exit to desktop app** closes Roblox completely when you leave a game. Anything that relies on going back to the Roblox app, such as picking another game from inside Roblox, stops working while it is on.
- **Discord status** is on by default: your Discord profile shows "Playing KoStrap" with the game you are in. Turning off "Show game activity" stops it. It also carries a "Join Kosers of Sonaria" button that invites people to the community server, which you can switch off. Letting friends join you and showing your Roblox account stay off unless you turn them on.

### Shortcut icons

Turning on "Extract Roblox icons to folder" under Settings > Shortcuts saves the launcher's set of Roblox icons into an `Icons` folder inside `%LOCALAPPDATA%\KoStrap`. To use one, right-click a shortcut, choose Properties, then Change Icon, then Browse, and pick a file from that folder.

### Mods

The mods folder mirrors Roblox's own folder layout. Any file you put there replaces the matching Roblox file each time Roblox starts, and survives Roblox updates. Use "Open mods folder" in Settings > Mods to get to it. Stick to cosmetic changes such as cursors, sounds and fonts.

Roblox's pointer is the Sonaria cursor by default; set "Mouse cursor" under Settings > Mods to Default to get Roblox's own back. A game that sets its own pointer still shows its own.

Roblox's own menus and chat use the Creatures of Sonaria font by default: Source Sans, the font the game's own interface uses, with its regular and bold weights, drawn a little larger so chat is easier to read. Fonts a game picked for itself, such as its HUD, titles and notification badges, are left exactly as the game made them. TickTracker's badge uses the same font. A font you choose yourself with "Choose font" still replaces the font everywhere. "Remove custom font" under Settings > Mods puts Roblox's own fonts back, and "Use the Creatures of Sonaria font" brings it back.

### Launch menu background

Under Settings > Look you can pick a picture or GIF of your own. It is shown dimmed behind the launch menu, and nothing is shown until you pick one.

### Notices and off switches

Each time it opens, the launcher reads one small file from the [`config` branch](https://github.com/saberlish/sonaria-launcher/tree/config) of this repository. Sonaria Software can use it to show a notice on the launch menu, or to switch off TickTracker, the Damage Counter, frame rates above 240, engine settings, or the font and cursor mods for everyone, for example if a game update breaks one of them. It cannot turn anything on, and the launch menu always names what has been switched off.

## Building

The launcher is a C# / WPF application. Every push is built by GitHub Actions (see `.github/workflows/ci.yml`), and pushing a tag starting with `v` publishes a release. The packaged tools the launcher downloads live on the `modules` branch.

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org). Only release builds made by GitHub Actions from this repository are signed, and each one is approved by hand. Team roles and details are in the [code signing policy](CODE_SIGNING_POLICY.md).

## Licence and credit

KoStrap is based on [Bloxstrap](https://github.com/bloxstraplabs/bloxstrap) and is released under the same MIT licence (see [LICENSE](LICENSE)). It is not affiliated with Bloxstrap or with Roblox.
