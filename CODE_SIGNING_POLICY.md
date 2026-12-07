# Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org).

Windows release executables of KoStrap (`KoStrap-v….exe` on the [Releases page](https://github.com/saberlish/sonaria-launcher/releases)) are signed through the SignPath Foundation programme for open-source software. The signature names **SignPath Foundation** as the publisher. This vouches that the file was built by GitHub Actions from the source code in this repository and has not been changed since.

## What is signed

- Only `KoStrap.exe`, built by the [CI workflow](.github/workflows/ci.yml) on GitHub-hosted runners from a `v…` release tag in this repository.
- Nothing built anywhere else is signed: no local builds, no builds from forks, and no files from other projects.
- TickTracker and the Damage Counter are downloaded by the launcher as zips. They run on the official Python runtime, which is signed by the Python Software Foundation. Their own files are Python source code in [`Modules/`](Modules) and are not signed by this project.

## Team roles

| Role | Members |
| --- | --- |
| Authors (trusted committers) | [saberlish](https://github.com/saberlish) |
| Reviewers (review changes from anyone else, such as pull requests) | [saberlish](https://github.com/saberlish) |
| Approvers (approve every signing request) | [saberlish](https://github.com/saberlish) |

Everyone in these roles uses multi-factor authentication on GitHub and on SignPath. Changes from anyone outside the table go through a pull request and are reviewed before they are merged. Every signing request is approved by hand on SignPath before anything is signed.

## Privacy

See the [privacy policy](PRIVACY.md). In short: KoStrap sends nothing about you anywhere, except your Roblox user ID and the time of each kill for the kill leaderboard, which you can switch off when installing or at any time in Settings.

## Reporting a problem

If you think a signed KoStrap file does something it shouldn't, open an issue in this repository or post in the bug-reports channel of the [Kosers of Sonaria Discord](https://discord.gg/koser).
