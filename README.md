<p align="center">
  <img src="docs/banner.png" alt="Alien Force Albedo Edition — Albedo's Alien Force pet for AntiGem" width="100%">
</p>

<h1 align="center">Alien Force Albedo Edition — Albedo's Alien Force Pet for AntiGem</h1>

<p align="center">
  <a href="https://rdnrdev.github.io/alienforce-albedo-pet/"><img src="https://img.shields.io/badge/site-live-ff4852?style=flat-square&labelColor=150708" alt="Landing page"></a>
  <a href="https://github.com/RDNRDEV/alienforce-albedo-pet/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/pack-v1.0.0-ff4852?style=flat-square&labelColor=150708" alt="Pack version 1.0.0"></a>
  <img src="https://img.shields.io/badge/36%20animations%20%2F%20185%20frames-ff4852?style=flat-square&labelColor=150708" alt="36 animations, 185 frames">
  <a href="https://github.com/RDNRDEV/alienforce-albedo-pet/actions/workflows/validate.yml"><img src="https://github.com/RDNRDEV/alienforce-albedo-pet/actions/workflows/validate.yml/badge.svg?branch=main" alt="Validate pet repository"></a>
  <a href="LICENSE-CODE"><img src="https://img.shields.io/badge/code%20license-MIT-ff4852?style=flat-square&labelColor=150708" alt="Code license: MIT"></a>
  <img src="https://img.shields.io/badge/artwork-fan--use%20only-ffc454?style=flat-square&labelColor=150708" alt="Artwork: fan use only">
</p>

<p align="center">
  <strong>Albedo's on-screen Alien Force forms</strong> as a smooth floating picture pet for <a href="https://github.com/SantoshKurmi/antigem">AntiGem</a>.<br>
  The official <strong>recalibrated Omnitrix</strong> watch (Albedo's replica looked identical) and its official dial, plus official artwork for <strong>all 10 forms Albedo uses in Ben 10: Alien Force</strong> — nine standard aliens and Ultimate Humungousaur — tap the watch and it transforms.<br>
  <a href="https://rdnrdev.github.io/alienforce-albedo-pet/"><strong>Landing page, install guide &amp; full gallery →</strong></a>
</p>

---

## Demo

<p align="center">
  <img src="docs/demo.gif" alt="Albedo Edition pet demo: idle recalibrated Omnitrix, activation, dial flash, Swampfire emerging in a crimson aura, then Albedo Time! montage through all 10 forms Albedo uses" width="100%">
</p>

<p align="center"><em>Tap → activated watch → transforming burst → dial flash → random form in a crimson aura (gold for Ultimate Humungousaur). The demo shows Swampfire and cycles through all 10 forms.</em></p>

---

## Install in AntiGem

### From the Pet Store (recommended)

1. Open AntiGem → **Settings → Pets → Pet Store**.
2. Tap **Add source** and paste:

   ```
   https://github.com/RDNRDEV/alienforce-albedo-pet
   ```

3. Find **Alien Force Albedo Edition ⌚** in the store and tap **Get**, then **Use**.

AntiGem reads `index.json` from this repository, downloads `dist/albedoalienforce.zip`, and checks its SHA-256 before installing. If the source list is empty after reinstalling AntiGem, just add the source again.

### Manually / offline backup

1. Download [`dist/albedoalienforce.zip`](dist/albedoalienforce.zip) (or from the [v1.0.0 release](https://github.com/RDNRDEV/alienforce-albedo-pet/releases/download/v1.0.0/albedoalienforce.zip)).
2. Open **Settings → Pets → Import a pack** and select the zip.
3. Pick **Alien Force Albedo Edition** under **Settings → Pets**.

The zip contains `pack.json` and its 36 sheets at the top level, so it also imports into any AntiGem or dsh-Go picture-pet setup. Keep a copy of `albedoalienforce.zip` on your phone, pendrive or cloud storage — it is the complete pet and restores offline even if GitHub is unavailable.

> **“Another pet with this id is installed”** means Alien Force Albedo Edition (`albedoalienforce`) is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall. It has its own id, so it installs alongside the separate Alien Force Omnitrix and every other Ben 10 pet.

### Verify the download

The SHA-256 of **v1.0.0** `albedoalienforce.zip` is:

```text
27a25f0f35d63c691b423bd03a1689520d38bbd51bb2f98f7a6a72fe3996dcc0
```

A matching checksum file is published at [`dist/albedoalienforce.zip.sha256`](dist/albedoalienforce.zip.sha256) and attached to the release. To verify on Linux/macOS/WSL:

```bash
cd dist
sha256sum -c albedoalienforce.zip.sha256
# albedoalienforce.zip: OK
```

---

## What it does

| | |
|---|---|
| **Idle / normal** | Official recalibrated Omnitrix watch artwork with its green glow (smooth, not pixel art) |
| **Thinking** | Watch with a soft energy pulse |
| **Working / activated** | Activated recalibrated Omnitrix with its green glow |
| **Overdrive / juggling / sweeping** | Brightened transforming watch with particle glow |
| **Notification / attention** | Official Omnitrix dial close-up from the watch artwork |
| **Error / sleeping / waking** | Shake, dimmed breathing, and a dedicated 3-frame waking pop |
| **Tap left / right / tickle** | Random transformation into one of all 10 forms |
| **Albedo Time!** | Special 15-frame montage that cycles through all 10 forms |
| **Other moves** | Dance, wave, hop, spin, look, love, happy, surprised, dizzy, angry, eat, yawn |
| **Reactions** | Annoyed and drag animations; soft bob/breathe/glow motion |

### Tap transformation

Every tap left, right or tickle picks one of the 10 forms at random:

1. Activated recalibrated Omnitrix
2. Brightened transforming watch (energy burst)
3. Official Omnitrix dial flash
4. The form emerges in a crimson aura — gold for Ultimate Humungousaur — with **emerge → peak → settle → peak → settle**, its **name bubble + sparkles + haptics** firing at the emerge frame

### The 10 forms Albedo uses in Alien Force

**Nine standard Alien Force aliens**

<p align="center">
  <a href="docs/aliens/bigchill.png">Big Chill</a> ·
  <a href="docs/aliens/diamondhead.png">Diamondhead</a> ·
  <a href="docs/aliens/echoecho.png">Echo Echo</a> ·
  <a href="docs/aliens/goop.png">Goop</a> ·
  <a href="docs/aliens/humungousaur.png">Humungousaur</a> ·
  <a href="docs/aliens/jetray.png">Jetray</a> ·
  <a href="docs/aliens/rath.png">Rath</a> ·
  <a href="docs/aliens/spidermonkey.png">Spidermonkey</a> ·
  <a href="docs/aliens/swampfire.png">Swampfire</a>
</p>

**One Ultimate form**

<p align="center">
  <a href="docs/aliens/ultimatehumungousaur.png">Ultimate Humungousaur</a>
</p>

All 10 are official character artworks from the Ben 10 Wiki, placed in original frames with glow, sparkles and motion — not redrawn approximations. Every artwork is used with only transparent borders trimmed. Ultimate Humungousaur uses the official **Negative Ultimate Humungousaur** artwork (Albedo's Ultimate Humungousaur), converted from WebP to PNG for the pack.

The roster is deliberately limited to the forms **Albedo is shown using in Ben 10: Alien Force**: Big Chill, Diamondhead, Echo Echo, Goop, Humungousaur, Jetray, Rath, Spidermonkey and Swampfire plus Ultimate Humungousaur. Other aliens in Ben's recalibrated Omnitrix (Alien X, Brainstorm, Chromastone, Lodestar, Nanomech, Water Hazard and the rest) are never used by Albedo and stay in the separate **Alien Force Omnitrix** pet.

**Goop caveat:** Albedo uses Goop on-screen in Alien Force, but his activation is an off-screen cameo, so there is no on-screen transformation scene for Goop. Goop is kept in the roster for completeness, with that caveat documented here and on the landing page.

**Why the standard art for Diamondhead, Swampfire and Echo Echo?** The wiki also lists *Negative Diamondhead*, *Negative Swampfire* and *Negative Echo Echo* for Albedo, but those files are marked as Crew's Unofficial Artwork. To keep the pack fully official-art based, the standard official Alien Force artwork is used for those three. Only Ultimate Humungousaur uses an Albedo-specific official artwork (`Negative_Ultimate_Humungousaur.png`).

**Why the green watch?** Albedo's Omnitrix replica looked identical to Ben's recalibrated Omnitrix on-screen, so the pet uses the official recalibrated Omnitrix artwork and dial unchanged, including its green glow. The Albedo theme shows in the crimson form auras/glows, the crimson UI and the gold accent for Ultimate Humungousaur.

<p align="center">
  <img src="docs/aliens-grid.png" alt="All 10 Albedo Edition forms: Big Chill, Diamondhead, Echo Echo, Goop, Humungousaur, Jetray, Rath, Spidermonkey, Swampfire and Ultimate Humungousaur" width="100%">
</p>

### Pack details

- Smooth picture pet, 200 × 200 art canvas, **36 animations**, **185 frames**
- **10 transformation animations** (`toBigChill` … `toUltimateHumungousaur`), each 8 frames: activated watch → transforming burst → dial flash → emerge → peak → settle → peak → settle (name bubble, sparkles and haptics at frame 3)
- The 15-frame `special` **Albedo Time!** montage cycles through all 10 forms after the dial flash
- 25 base state, move and reaction animations, including a dedicated 3-frame waking animation (`bonus.waking`, `wakeMs` 4500)
- 36 sheets, largest 2800 × 400 px (all within AntiGem's pack limits: 3.8 MB zip, ≤ 96 sheets, ≤ 4096 px per side)
- Text bubbles and haptics only — AntiGem picture pets do not support custom audio/voice
- `pack.json` schema 1 + `antigem` block; watch scale 1.0, full 200 × 200 hit box
- Preview: [`pets/albedoalienforce/preview.png`](pets/albedoalienforce/preview.png)

---

## FAQ

**Is Alien Force Albedo Edition in the official AntiGem Pet Store?**
No. The official `antigem/antigem_pets` store requires original characters/artwork with no existing brands, so a Ben 10 fan pet can't be listed there. It is hosted here as a public community source: add `https://github.com/RDNRDEV/alienforce-albedo-pet` via **Pet Store → Add source** and install it with the same **Get** flow.

**Is this a duplicate of the Alien Force Omnitrix pet?**
No — they are separate pets with different rosters and ids. **Alien Force Omnitrix** (`alienforce`) has the 13 aliens Ben uses in Alien Force (Alien X, Brainstorm, Chromastone, Lodestar, Nanomech, Water Hazard and others included). **Alien Force Albedo Edition** (`albedoalienforce`) has only the 10 forms Albedo uses on-screen — the nine standard aliens listed above plus Ultimate Humungousaur. Both can be installed at the same time.

**Why these 10 forms and not all 20 in Ben's recalibrated Omnitrix?**
Because Albedo only uses these 10 in Ben 10: Alien Force. The rest of Ben's recalibrated roster is never used by Albedo in the series. See the roster scope notes above.

**Why is Goop included if Albedo never transforms into him on-screen?**
Albedo uses Goop on-screen in a cameo, but the activation happens off-screen. Goop is kept so the roster reflects every form Albedo uses in Alien Force; the off-screen caveat is documented in the README, landing page, `NOTICE.md` and `CHANGELOG.md`.

**Is Ultimate Humungousaur's artwork official?**
Yes. It is the official **Negative Ultimate Humungousaur** artwork from the Ben 10 Wiki (`File:Negative Ultimate Humungousaur.png`), Albedo's Ultimate Humungousaur. It was converted from WebP to PNG so the frame builder could load it; shapes and colors are untouched.

**I got “Another pet with this id is installed” — what now?**
That means Alien Force Albedo Edition (`albedoalienforce`) is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall from the source. It installs alongside the Alien Force Omnitrix because the ids differ.

**Does the pet have sound?**
No. AntiGem picture pets don't support custom audio or voices. The Albedo Edition uses official artwork, motion, green watch glow, crimson form glow and sparkles (gold for Ultimate Humungousaur), text speech bubbles (`Swampfire!`, `Goop!`, `Ultimate Humungousaur!`, `It's Albedo Time!` …) and haptic feedback only.

**How do I back it up or restore it after reinstalling AntiGem?**
Keep `albedoalienforce.zip` in Downloads, on a pendrive or in cloud storage. To restore: **Settings → Pets → Import a pack** → choose the zip → select **Alien Force Albedo Edition**. If GitHub is reachable, adding the source link again also works.

**What version of AntiGem do I need?**
Any AntiGem build whose Pets settings include **Pet Store → Add source** and **Import a pack** and that supports picture pets (pack schema 1). If those buttons are missing, update AntiGem first.

**Why is the license split between MIT and fan-use?**
The original code, tooling, store metadata and docs are MIT-licensed ([`LICENSE-CODE`](LICENSE-CODE)); the official Ben 10 artwork, characters and names remain © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery and are shared for non-commercial fan use only. See [Licensing](#licensing) below.

**Can I use it over other apps / home screen?**
The pet runs inside AntiGem. For floating over other apps, enable AntiGem's overlay option (for example **Show over other apps**) in AntiGem settings; the pack itself does not require extra permissions.

**Can I edit or reuse parts of the repository?**
Yes — scripts, validation tooling, site code and docs are MIT; reuse them freely. If you redistribute artwork or images containing it, keep the fan-use notice and credits, don't sell them, and don't claim ownership.

---

## Repository layout

```text
index.json                              AntiGem Pet Store source index
dist/albedoalienforce.zip               downloadable pet pack (pack.json + 36 PNG sheets, 3.8 MB)
dist/albedoalienforce.zip.sha256        SHA-256 checksum for the pack
pets/albedoalienforce/store.json        store listing
pets/albedoalienforce/preview.png       store preview (recalibrated Omnitrix watch)
pets/albedoalienforce/pack/             unpacked pack (pack.json + 36 sheets)
docs/index.html                         GitHub Pages landing page (install, features, 10-form gallery, FAQ)
docs/demo.gif                           animated demo (Swampfire + all 10 forms)
docs/banner.png                         README cover (1280×520)
docs/social-preview.png                 1280×640 social card
docs/aliens-grid.png                    gallery grid of all 10 forms
docs/aliens/<slug>.png                  individual form cards (10)
docs/favicon.svg                        landing page favicon
tools/validate.py                       validates store index, pack, zip, checksum and docs
.github/workflows/validate.yml          CI validation on every push / PR
LICENSE-CODE                            MIT license for original code, tooling and docs
NOTICE.md                               credits + fan-use terms for official artwork
CHANGELOG.md                            release notes and repository changes
```

### Validation

Every push and pull request runs `python3 tools/validate.py` via GitHub Actions. It checks:

- `index.json` and `store.json` metadata agree, and hashes/sizes match the actual files
- all 36 animations / 185 frames, sheet dimensions, states, reactions, all 10 form transformations and the `special` move
- every transformation lists the expected 8-step sequence and name bubble (`<Form>!`) on frame 3
- `dist/albedoalienforce.zip` contents match `pets/albedoalienforce/pack/` and contain no unsafe paths
- `dist/albedoalienforce.zip.sha256` matches the zip
- docs assets exist (including all 10 form cards), have valid PNG/GIF signatures, and the social preview is under 1 MB

Run it locally from the repo root:

```bash
python3 tools/validate.py
```

---

## Licensing

This repository uses two layers:

- **Original code, tooling, metadata and documentation — MIT.** See [`LICENSE-CODE`](LICENSE-CODE). This covers the validation/build scripts, landing page code, store metadata, README and changelog.
- **Official Ben 10 artwork, characters, names and logos — fan use only.** Everything © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery. Not covered by MIT; not for sale. This includes the pet pack, preview, demo GIF, banner, social preview and form cards.
- There is **no root `LICENSE` file** claiming an open-source license over the whole repository for this reason.

This is an **unofficial, non-commercial fan-made pet** and is not affiliated with, sponsored by or endorsed by Cartoon Network, Warner Bros. Discovery, the Ben 10 Wiki, or the AntiGem team. It is intentionally **not listed in the official `antigem/antigem_pets` store**; it uses AntiGem's **Pet Store → Add source** community source feature instead. If you are a rights holder and would like this fan pack removed, please open an issue and it will be taken down.

Full image credits and terms: [`NOTICE.md`](NOTICE.md).

---

## Changelog & version

- **1.0.0** — initial public release of **Alien Force Albedo Edition**: the official recalibrated Omnitrix watch and dial with official artwork for all 10 forms Albedo uses in Ben 10: Alien Force (Big Chill, Diamondhead, Echo Echo, Goop, Humungousaur, Jetray, Rath, Spidermonkey, Swampfire and Ultimate Humungousaur). 36 animations / 185 frames, random tap transformations, 15-frame Albedo Time! montage, full state and move set. Pack: 36 sheets, 3,978,019 bytes, SHA-256 `27a25f0f35d63c691b423bd03a1689520d38bbd51bb2f98f7a6a72fe3996dcc0`. Public GitHub release **v1.0.0** with `albedoalienforce.zip`.

<p align="center"><strong>It's Albedo Time!</strong> ⌚</p>
