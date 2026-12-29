# Changelog

All notable changes to the **Alien Force Albedo Edition — Albedo's Ben 10: Alien Force
Pet for AntiGem** repository are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

The pet pack version is independent from repository/documentation updates.
The current pack version is **1.0.0**.

## [Unreleased]

## [1.0.0] - 2026-12-29

### Added
- Initial public release of **Alien Force Albedo Edition** — the forms Albedo uses
  on-screen in *Ben 10: Alien Force* as a picture pet for AntiGem.
- Official **Recalibrated Omnitrix** watch and dial artwork from the Ben 10 Wiki
  (`File:Recalibrated Omnitrix.png`), used unchanged including its green glow.
  Albedo's Omnitrix replica looked identical to Ben's recalibrated Omnitrix
  on-screen, and the wiki has no separate clean official render of the replica.
- Official artwork for all **10 forms Albedo uses in Ben 10: Alien Force**:
  Big Chill, Diamondhead, Echo Echo, Goop, Humungousaur, Jetray, Rath,
  Spidermonkey, Swampfire and Ultimate Humungousaur.
  - The nine standard aliens use the same official artworks as the Alien Force
    Omnitrix pet (`OV_BigChill.png`, `Diamondhead_OV.png`, `FullEchoEchoArt1.png`,
    `Goop_art.png`, `Humungousaur_omniverse_official.png`, `JetrayProfilePicture.png`,
    `Rath_luchador_official.png`, `Spidermonkey_omniverse_profile.png`,
    `Swampfire_ov2.png`).
  - Ultimate Humungousaur uses the official Albedo-specific
    `File:Negative Ultimate Humungousaur.png` artwork, converted from WebP to a
    real PNG for the frame builder.
  - The wiki's *Negative Diamondhead*, *Negative Swampfire* and *Negative Echo Echo*
    files are marked as Crew's Unofficial Artwork and were **not** used; the
    standard official artworks are used for those three instead.
- **Goop inclusion with caveat:** Albedo uses Goop on-screen in a cameo, but his
  activation happens off-screen. Goop is kept in the roster for completeness and
  the off-screen activation is documented in the README, landing page, `NOTICE.md`
  and this changelog.
- **36 animations / 185 frames**: 25 base state, move and reaction animations
  (including a dedicated 3-frame waking animation), 10 `to<Form>` transformation
  animations and the 15-frame `special` **Albedo Time!** montage.
- 8-step tap transformation for every form (activated watch → transforming burst →
  dial flash → emerge → peak → settle → peak → settle), with the name bubble,
  sparkles and haptic firing on frame 3. Form glow is Albedo crimson, with a gold
  accent for Ultimate Humungousaur; the watch keeps its official green glow.
- Random form transformation on tap / tickle across all 10 forms, plus full state,
  move and reaction set in the Albedo crimson/gold theme.
- AntiGem Pet Store source (`index.json`), own-store layout, preview image,
  repository README, fan-use `NOTICE.md`, code-only `LICENSE-CODE` and
  `tools/validate.py` with GitHub Actions CI.
- Animated demo GIF (`docs/demo.gif`) showing idle watch → activation → dial flash
  → Swampfire in a crimson aura → montage through all 10 forms.
- Gallery of all 10 forms as individual cards (`docs/aliens/*.png`, Ultimate
  Humungousaur with gold accent), a combined grid (`docs/aliens-grid.png`), README
  banner (`docs/banner.png`), custom 1280×640 social preview
  (`docs/social-preview.png`) and a landing page (`docs/index.html`) with install
  steps, feature overview, full gallery, FAQ and fan-use notice.
- `dist/albedoalienforce.zip` (3,978,019 bytes, SHA-256
  `27a25f0f35d63c691b423bd03a1689520d38bbd51bb2f98f7a6a72fe3996dcc0`) and
  `dist/albedoalienforce.zip.sha256` checksum file.
- Public GitHub release **v1.0.0** with `albedoalienforce.zip` and its checksum.

### Notes
- The roster deliberately excludes the other aliens in Ben's recalibrated Omnitrix
  (Alien X, Brainstorm, Chromastone, Lodestar, Nanomech, Water Hazard and the rest)
  because Albedo never uses them in Alien Force; they remain in the separate
  **Alien Force Omnitrix** pet (`alienforce`). Both pets install side by side.
- The artwork remains **fan-use only, not for sale**. Original code, tooling,
  metadata and documentation are MIT licensed in `LICENSE-CODE`; there is no
  root `LICENSE` file covering the official artwork.

[Unreleased]: https://github.com/RDNRDEV/alienforce-albedo-pet/commits/main
[1.0.0]: https://github.com/RDNRDEV/alienforce-albedo-pet/releases/tag/v1.0.0
