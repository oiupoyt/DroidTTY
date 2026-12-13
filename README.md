<p align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="DroidTTY: a green CRT terminal with the DroidTTY logo, a short boot sequence and the line: boot your phone like it's 1985">
</p>

<p align="center">
  <a href="https://github.com/oiupoyt/DroidTTY/stargazers"><img src="https://droidtty.oiupoyt.space/badge/stars.svg" height="30" alt="stars"></a>
  <a href="https://github.com/oiupoyt/DroidTTY/releases"><img src="https://droidtty.oiupoyt.space/badge/downloads.svg" height="30" alt="downloads"></a>
  <a href="https://github.com/oiupoyt/DroidTTY/releases/latest"><img src="https://droidtty.oiupoyt.space/badge/release.svg" height="30" alt="latest release"></a>
  <a href="https://github.com/oiupoyt/DroidTTY/actions/workflows/android.yml"><img src="https://droidtty.oiupoyt.space/badge/build.svg" height="30" alt="build status"></a>
  <img src="https://droidtty.oiupoyt.space/badge/android.svg" height="30" alt="android 8.0 or newer">
  <a href="LICENSE"><img src="https://droidtty.oiupoyt.space/badge/license.svg" height="30" alt="license GPL-3.0"></a>
</p>

<p align="center">
  <a href="https://github.com/oiupoyt/DroidTTY/releases/latest/download/DroidTTY.apk"><img src="https://droidtty.oiupoyt.space/badge/apk.svg" height="36" alt="download the apk"></a>
  <a href="https://droidtty.oiupoyt.space"><img src="https://droidtty.oiupoyt.space/badge/website.svg" height="36" alt="website: droidtty.oiupoyt.space"></a>
  <a href="docs/GALLERY.md"><img src="https://droidtty.oiupoyt.space/badge/gallery.svg" height="36" alt="gallery"></a>
  <a href="docs/MANUAL.md"><img src="https://droidtty.oiupoyt.space/badge/manual.svg" height="36" alt="user manual"></a>
</p>

**Boot your phone like it's 1985.** A retro CRT launcher for Android.

Your apps as a short list of text entries, in front of a live readout of the phone: status rows,
process and connection tables, a scrolling event log. Around it: an always-on display with animated
ASCII looks and lock screens that boot like a PC. Everything can be dressed as an old CRT, or left plain.

DroidTTY is its own project, separate from and not affiliated with SysReadout. It is heavily inspired by
[AndSni's SysReadout Launcher](https://github.com/AndSni/SysReadout-Launcher), whose code it started from:
the text launcher, the readout, the system monitor and the CRT themes began there. The always-on display,
lock screens, own PIN lock and everything since are DroidTTY's own.

<table>
  <tr>
    <td><img src="site/assets/shots/home-green.webp" alt="Home screen, green p1 preset: live readout behind the clock and three pinned apps"></td>
    <td><img src="site/assets/shots/home-space.webp" alt="Home screen, deep space preset in ice blue"></td>
    <td><img src="site/assets/shots/home-arcade.webp" alt="Home screen, arcade preset in pink and cyan pixel font"></td>
    <td><img src="site/assets/shots/home-mono.webp" alt="Home screen, white CRT preset with curvature and scanlines"></td>
  </tr>
  <tr>
    <td><img src="docs/gallery/aod/fire.gif" alt="Always-on display, doom fire: ASCII flames rising under the clock"></td>
    <td><img src="docs/gallery/lock/arch.gif" alt="Lock screen, arch linux preset: GRUB, initramfs hooks, systemd units, then the login prompt"></td>
    <td><img src="docs/gallery/aod/cube.gif" alt="Always-on display, a spinning ASCII cube above the clock"></td>
    <td><img src="docs/gallery/aod/aquarium.gif" alt="Always-on display, aquarium: ASCII fish, bubbles and seaweed"></td>
  </tr>
</table>

<p align="center"><sub>Top: screenshots from a phone. Bottom: the app's own frames. Every look and preset is in the <a href="docs/GALLERY.md">gallery</a>.</sub></p>

## Features

**Launcher**
- Pinned apps as text entries; a searchable drawer (prefix, initials, substring; opens a single match by itself).
- Gestures: up for apps, down for Android's notifications, left/right for an app you choose, double-tap to lock, long-press for settings.
- Hidden apps, renaming, work profiles. Android's status bar, or just its clock, can be hidden.
- Safe mode: should it crash twice right after starting, it comes back as a plain launcher, with the crash report under settings › about.

**Readout**
- 52 optional status rows: CPU, memory, swap, thermal headroom, battery current and watts, network speed, Wi-Fi and mobile signal, IP, storage, build properties, GPU, sensors, sunrise, moon phase and more.
- An editable banner with live placeholders (`{year}`, `{device}`, `{android}`…).
- An event stream: network and power changes, installs, app switches, background services.
- Two layouts: **classic** (rows, tables and stream in fixed places) or **feed** (one list; new lines push old ones off).

**System monitor** (each part optional)
- **[Shizuku](https://shizuku.rikka.app/)**: processes by CPU or memory, every connection per app with server names, wakelocks, per-app battery drain, temperatures, per-core load, system errors from logcat. On phones where Shizuku can't start DroidTTY's helper (some Android 16 ROMs), it falls back to Shizuku's own shell by itself.
- **Usage access**: screen time, unlocks, traffic per app, data this month.
- **Notification access**: a notification log and per-app table, and what's playing.
- **DNS monitor**: a local VPN carrying only DNS, showing which app looks up which server.
- **Location / phone / Bluetooth / activity**: GPS and satellites, serving cell and 5G/LTE-CA details, Bluetooth devices with battery, steps.

**Always-on display** (19 looks)
- Animated ASCII: doom fire, starfield, game of life, spinning cube, rain on glass, aquarium, oscilloscope, pong, plasma, DNA helix, matrix rain.
- Still: minimal clock, terminal status rows, shell prompt, log tail, neofetch, tty clock, htop meters, binary clock.
- Size, brightness, colour, position (top/middle/bottom, left/centre/right, nudges, margins), burn-in shift and timeout. Shows while charging or always, waits for the charger below a battery level, goes dark in a pocket and never shows during calls. Also offered as Android's screen saver.

**Lock screen** (10 presets)
- Arch Linux (GRUB, initramfs hooks, systemd units, login), bootline, BIOS flash, DOS prompt, unix login, GRUB menu, Commodore 64, kernel panic, ssh login, "wake up".
- Built from the phone's real kernel, memory, storage, network and battery; a value the phone doesn't give is left out.
- Either over Android's lock (a tap goes straight to Android's PIN pad and fingerprint), or as DroidTTY's own PIN lock for phones with no Android lock: PBKDF2-hashed PIN, shuffled or standard keypad, escalating lockout, shake and buzz on a wrong PIN, Android's shade, recents and apps blocked while locked. The own lock has no fingerprint and doesn't encrypt your data; the manual says exactly what it can and can't stop.

**Look**
- 11 presets (green-phosphor and amber DOS terminals among them), each with a matching always-on look and lock screen, plus your own; 11 bundled fonts and your own .ttf/.otf, with size, weight, spacing, case and colour per element.
- CRT effects: glow, scanlines, curvature, vignette, colour fringe, flicker, grain.

Everything is explained in the **[user manual](docs/MANUAL.md)**.

## Install

Download from [droidtty.oiupoyt.space](https://droidtty.oiupoyt.space/#download), or `DroidTTY.apk` from the [latest release](https://github.com/oiupoyt/DroidTTY/releases/latest) (also on [Forgejo](https://git.oiupoyt.space/oiupoyt/DroidTTY/releases)) and open it (allow "install unknown apps"). DroidTTY has its own app id, `space.oiupoyt.droidtty`, so it installs beside SysReadout rather than over it. An F-Droid listing [is in review](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/59422).

Then make it your home screen: **Settings › Apps › Default apps › Home app › DroidTTY**.

Requires Android 8.0 (API 26) or newer; curvature and colour fringe need Android 13.

## Permissions

Nothing beyond the basics is used until you switch on the feature that needs it, and runtime permissions are requested at that moment.

| Permission | Used for | When |
|---|---|---|
| Network state, Wi-Fi state | connection type, IP, Wi-Fi signal rows | install-time, no prompt |
| Change Wi-Fi state | asking for a fresh scan for the *nearby networks* row | install-time |
| Expand status bar | swipe down for Android's notifications | install-time |
| Request delete packages | *uninstall* in the drawer's long-press menu (Android still asks you to confirm) | install-time |
| Set alarm | tapping the clock opens your alarms | install-time |
| Query all packages | real app names for system processes, connections and traffic | install-time |
| Set wallpaper | lock-screen image or log snapshot | only if you choose it |
| Internet | the update check (once a day, one small version file from this repo's GitHub release; off under settings › about) and the optional DNS monitor, which relays your apps' own lookups to your network's own DNS servers | update check on by default; DNS monitor only if you switch it on |
| Install packages | installing a downloaded update; Android's installer asks first | only when you tap an update |
| Usage access | screen time, traffic, app switches | you grant it in Android settings |
| Notification access | notification log and per-app table, what's playing | you grant it in Android settings |
| Accessibility (lock service) | double-tap to lock; draws the always-on display and lock screens over other windows; while the own PIN lock is up, watches which window opens to close it, never window content | you enable it in Android settings |
| Display over other apps | always-on display and lock cover without the lock service | you grant it in Android settings |
| Foreground service, notifications, wake lock | the fallback screen service, and waking the screen for the always-on display | only if you switch one on |
| Location | GPS, satellites, Wi-Fi name, nearby networks, cell tower, sunrise rows | asked when you switch one on |
| Phone | 5G/LTE link details | asked when you switch it on |
| Bluetooth connect | connected devices and their battery | asked when you switch it on |
| Physical activity | step count | asked when you switch it on |
| Bluetooth (Android ≤ 11) | reading whether Bluetooth is on | install-time on old Android |

## Privacy

The full policy is at [droidtty.oiupoyt.space/privacy](https://droidtty.oiupoyt.space/privacy).

No ads, no analytics, no tracking, no accounts. The daily update check downloads one public file and sends nothing about you or your phone. Everything is read on the phone and kept in memory; nothing is written anywhere except your settings, the own lock's PIN hash (in storage that's never backed up), and, if DroidTTY crashes, the last crash report, which stays on the phone until you share or delete it. The log stops when the home screen isn't visible.

## Build

Requirements: JDK 17 or 21, Android SDK (compileSdk 36).

```sh
./gradlew :app:assembleGithubDebug :app:lintGithubDebug :app:testGithubDebugUnitTest
```

Three builds share the code and differ only in how updates arrive: `github` (installs its own updates), `fdroid` and `play` (notify, and the store installs).

The Gradle root is the repository root; the app module is `app/`. The gallery's images are drawn from the app's own frame code; see [docs/GALLERY.md](docs/GALLERY.md#regenerating). The banner comes from `tools/readme/make_banner.py`, and the badges are drawn by the website's worker (`worker/badges.js`).

### Release signing

Release builds are signed from a `keystore.properties` file at the repository root, which is **not** in git:

```properties
storeFile=/absolute/path/to/droidtty-release.p12
storePassword=…
keyAlias=sysreadout
keyPassword=…   # PKCS12 keystores: same as storePassword
```

Without it, `assembleRelease` produces an unsigned APK. CI gets the same values from repository secrets (`RELEASE_KEYSTORE_B64`, `RELEASE_KEYSTORE_PASSWORD`, `RELEASE_KEY_ALIAS`, `RELEASE_KEY_PASSWORD`).

### Releasing a version

1. Bump `versionCode` (+1) and `versionName` in `app/build.gradle.kts`, and add `metadata/en-US/changelogs/<versionCode>.txt`.
2. Push to `main`: CI publishes a rolling `latest` release on GitHub and mirrors it to Forgejo (needs the `FORGEJO_TOKEN` secret).
3. Tag the commit `vX.Y.Z` and push the tag: `release-tag.yml` publishes a permanent release on both, with `DroidTTY.apk` (the GitHub build, which installs its own updates), `DroidTTY-fdroid.apk` (what F-Droid's reproducible build is checked against) and `DroidTTY-play.aab` (for Google Play; see [docs/PLAY.md](docs/PLAY.md)).
4. Add the new version to `Builds` in `.fdroid.yml` (`gradle: [fdroid]`) and bump `CurrentVersion`.

Signing certificate SHA-256: `39caf48edfbc24d784220093324df2efab10620f457a01ba68a6e1b58ac277e8`

## Credits

- [SysReadout Launcher](https://github.com/AndSni/SysReadout-Launcher) by AndSni (GPL-3.0): heavy inspiration, and the code DroidTTY started from.
- Fonts (licences in [`app/src/main/assets/licenses`](app/src/main/assets/licenses), also viewable in the app under settings › about):
  JetBrains Mono, IBM Plex Mono, Space Mono, Share Tech Mono, VT323, Major Mono Display, Press Start 2P and Silkscreen under the SIL Open Font License 1.1;
  Px437 IBM VGA 8x16 by VileR ([int10h.org](https://int10h.org/oldschool-pc-fonts/)) under CC BY-SA 4.0.
- [Shizuku](https://github.com/RikkaApps/Shizuku-API) API (MIT), [Haze](https://github.com/chrisbanes/haze) (Apache-2.0), AndroidX and Jetpack Compose (Apache-2.0).
- Inspired by [Olauncher](https://github.com/tanujnotes/Olauncher) and [mLauncher](https://github.com/CodeWorksCreativeHub/mLauncher).

## License

GPL-3.0, see [`LICENSE`](LICENSE).
