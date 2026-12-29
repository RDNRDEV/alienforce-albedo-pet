#!/usr/bin/env python3
"""Validate the Alien Force Albedo Edition pet repository (store index, pack, zip, checksum and docs assets).

Standard library only. Run from anywhere:

    python3 tools/validate.py

Exit code 0 when everything passes, 1 when any check fails.
"""
from __future__ import annotations

import hashlib
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PET_DIR = ROOT / "pets" / "albedoalienforce"
PACK_DIR = PET_DIR / "pack"
DIST_ZIP = ROOT / "dist" / "albedoalienforce.zip"
CHECKSUM_FILE = ROOT / "dist" / "albedoalienforce.zip.sha256"
REPO_SLUG = "RDNRDEV/alienforce-albedo-pet"

EXPECTED_ALIENS = {
    "toBigChill": "Big Chill",
    "toDiamondhead": "Diamondhead",
    "toEchoEcho": "Echo Echo",
    "toGoop": "Goop",
    "toHumungousaur": "Humungousaur",
    "toJetray": "Jetray",
    "toRath": "Rath",
    "toSpidermonkey": "Spidermonkey",
    "toSwampfire": "Swampfire",
    "toUltimateHumungousaur": "Ultimate Humungousaur",
}
ALIEN_SLUGS = [
    "bigchill", "diamondhead", "echoecho", "goop", "humungousaur",
    "jetray", "rath", "spidermonkey", "swampfire", "ultimatehumungousaur",
]
EXCLUDED_ALIENS = {
    "toAlienX": "alienx",
    "toBrainstorm": "brainstorm",
    "toChromastone": "chromastone",
    "toLodestar": "lodestar",
    "toNanomech": "nanomech",
    "toMurkUpchuck": "murkupchuck",
}
EXPECTED_ANIMATIONS = 36
EXPECTED_FRAMES = 185
EXPECTED_SPECIAL_FRAMES = 15
EXPECTED_ZIP_SIZE = 3978019
EXPECTED_ZIP_SHA = "27a25f0f35d63c691b423bd03a1689520d38bbd51bb2f98f7a6a72fe3996dcc0"
TRANSFORM_MS = [90, 110, 100, 110, 100, 140, 160, 300]
REQUIRED_STATES = [
    "idle", "thinking", "working", "juggling", "sweeping",
    "notification", "attention", "error", "sleeping", "waking",
]
REQUIRED_REACTIONS = ["tapLeft", "tapRight", "tickle", "annoyed", "drag"]
DOC_ASSETS = [
    "banner.png", "demo.gif", "aliens-grid.png", "social-preview.png", "index.html",
    "favicon.svg",
] + [f"aliens/{slug}.png" for slug in ALIEN_SLUGS]

errors: list[str] = []
warnings: list[str] = []


def check(cond: bool, message: str) -> bool:
    if not cond:
        errors.append(message)
    return cond


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def png_info(data: bytes, label: str) -> tuple[int, int] | None:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{label}: not a PNG file")
        return None
    if data[12:16] != b"IHDR":
        errors.append(f"{label}: PNG missing IHDR chunk")
        return None
    w, h = struct.unpack(">II", data[16:24])
    check(w > 0 and h > 0, f"{label}: invalid PNG dimensions {w}x{h}")
    return w, h


def validate_store_and_index() -> tuple[dict, dict]:
    # --- store.json ---
    store_path = PET_DIR / "store.json"
    store: dict = {}
    if check(store_path.is_file(), "pets/albedoalienforce/store.json: missing"):
        try:
            store = json.loads(store_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"store.json: invalid JSON: {exc}")
    if store:
        for key in ["id", "name", "version", "description", "authors", "license"]:
            check(bool(store.get(key)), f"store.json: missing field '{key}'")
        check(store.get("id") == "albedoalienforce", "store.json: id must be 'albedoalienforce'")
        check(store.get("name") == "Alien Force Albedo Edition", "store.json: name must be 'Alien Force Albedo Edition'")
        check(store.get("version") == "1.0.0", "store.json: version must be '1.0.0'")
        check("10 forms Albedo uses" in str(store.get("description", "")),
              "store.json: description must mention the 10 forms Albedo uses")
        check(len(str(store.get("description", ""))) <= 300, "store.json: description longer than 300 chars")
        check(store.get("authors") and isinstance(store["authors"], list), "store.json: authors must be a non-empty list")
        check(store.get("source") == f"https://github.com/{REPO_SLUG}",
              "store.json: unexpected source URL")

    # --- index.json ---
    index: dict = {}
    index_path = ROOT / "index.json"
    if check(index_path.is_file(), "index.json: missing"):
        try:
            index = json.loads(index_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"index.json: invalid JSON: {exc}")
    if index and store:
        check(index.get("format") == "antigem-pet-index", "index.json: wrong format")
        check(index.get("format_version") == 1, "index.json: wrong format_version")
        check(index.get("repository") == REPO_SLUG, "index.json: wrong repository")
        pets = index.get("pets") or []
        check(len(pets) == 1, f"index.json: expected 1 pet, found {len(pets)}")
        if pets:
            entry = pets[0]
            check(entry.get("id") == store.get("id"), "index.json: pet id differs from store.json")
            check(entry.get("name") == store.get("name"), "index.json: name differs from store.json")
            check(entry.get("version") == store.get("version"), "index.json: version differs from store.json")
            check(entry.get("license") == store.get("license"), "index.json: license differs from store.json")
            check(entry.get("description") == store.get("description"), "index.json: description differs from store.json")
            check(set(entry.get("tags") or []) == set(store.get("tags") or []), "index.json: tags differ from store.json")
            check(entry.get("zip") == "dist/albedoalienforce.zip", "index.json: zip must be dist/albedoalienforce.zip")
            check(entry.get("preview") == "pets/albedoalienforce/preview.png", "index.json: unexpected preview path")
            check(bool(entry.get("sha256")), "index.json: missing sha256")
            check(bool(entry.get("preview_sha256")), "index.json: missing preview_sha256")
            check(entry.get("pixel_art") is False, "index.json: pixel_art must be false")
            check(entry.get("animations") == EXPECTED_ANIMATIONS, "index.json: wrong animation count")
            check(entry.get("frames") == EXPECTED_FRAMES, "index.json: wrong frame count")
            check(set(entry.get("states") or []) == set(REQUIRED_STATES), "index.json: wrong states list")
            check(set(entry.get("reactions") or []) == set(REQUIRED_REACTIONS), "index.json: wrong reactions list")
            check(entry.get("size") == DIST_ZIP.stat().st_size if DIST_ZIP.is_file() else False,
                  "index.json: size does not match dist/albedoalienforce.zip")
            check(not entry.get("min_app"), "index.json: min_app should be empty for a picture pet")
            check(entry.get("source") == f"https://github.com/{REPO_SLUG}/tree/main/pets/albedoalienforce",
                  "index.json: unexpected source path")
            for field in ["commit", "preview_commit"]:
                value = entry.get(field)
                check(value is None or value == "" or (isinstance(value, str) and len(value) == 40 and
                      all(c in "0123456789abcdef" for c in value)),
                      f"index.json: {field} must be a full 40-char commit, empty or omitted")

    preview_path = PET_DIR / "preview.png"
    if check(preview_path.is_file(), "pets/albedoalienforce/preview.png: missing"):
        dims = png_info(preview_path.read_bytes(), "pets/albedoalienforce/preview.png")
        check(dims == (256, 256), f"preview.png: expected 256x256, got {dims[0] if dims else '?'}x{dims[1] if dims else '?'}")
        if index.get("pets"):
            check(sha256_file(preview_path) == index["pets"][0].get("preview_sha256"),
                  "index.json: preview_sha256 does not match pets/albedoalienforce/preview.png")

    # --- checksum file + zip hash ---
    if check(DIST_ZIP.is_file(), "dist/albedoalienforce.zip: missing"):
        zip_sha = sha256_file(DIST_ZIP)
        check(DIST_ZIP.stat().st_size == EXPECTED_ZIP_SIZE,
              f"dist/albedoalienforce.zip: expected {EXPECTED_ZIP_SIZE} bytes, got {DIST_ZIP.stat().st_size}")
        check(zip_sha == EXPECTED_ZIP_SHA, "dist/albedoalienforce.zip: unexpected SHA-256")
        if index.get("pets"):
            check(zip_sha == index["pets"][0].get("sha256"),
                  "dist/albedoalienforce.zip: SHA-256 does not match index.json")
        if check(CHECKSUM_FILE.is_file(), "dist/albedoalienforce.zip.sha256: missing"):
            lines = [ln.strip() for ln in CHECKSUM_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
            check(len(lines) == 1, "dist/albedoalienforce.zip.sha256: expected exactly one line")
            if lines:
                parts = lines[0].split()
                check(len(parts) >= 2 and parts[0] == zip_sha and parts[1].lstrip("*") == "albedoalienforce.zip",
                      "dist/albedoalienforce.zip.sha256: checksum or filename mismatch")
    return store, index


def validate_pack(pack: dict, label: str, png_lookup) -> set[str]:
    """Validate a pack.json. png_lookup(name) returns (bytes|None, label)."""
    check(isinstance(pack, dict), f"{label}: pack.json must be an object")
    if not isinstance(pack, dict):
        return set()
    check(pack.get("schema") == 1, f"{label}: schema must be 1")
    check(pack.get("id") == "albedoalienforce", f"{label}: id must be 'albedoalienforce'")
    check(pack.get("pixelArt") is False, f"{label}: pixelArt must be false")
    check(pack.get("source") == f"https://github.com/{REPO_SLUG}", f"{label}: wrong source URL")
    check(pack.get("scale") == 1, f"{label}: scale must be 1")
    canvas = pack.get("canvas") or {}
    check(canvas.get("w") == 200 and canvas.get("h") == 200, f"{label}: canvas must be 200x200")
    check(pack.get("contentBox") == {"x": 24, "y": 32, "w": 152, "h": 135}, f"{label}: unexpected contentBox")
    check(pack.get("anchor") == {"x": 100, "baseline": 167}, f"{label}: unexpected anchor")
    check(isinstance(pack.get("animations"), dict), f"{label}: animations must be an object")
    anims = pack.get("animations") or {}
    for excluded in EXCLUDED_ALIENS:
        check(excluded not in anims, f"{label}: excluded form '{excluded}' must not be in the pack")
    check("10 forms Albedo uses" in str(pack.get("description", "")),
          f"{label}: description should mention the 10 forms Albedo uses")
    check(len(anims) == EXPECTED_ANIMATIONS,
          f"{label}: expected {EXPECTED_ANIMATIONS} animations, found {len(anims)}")
    total_frames = 0
    used_sheets: set[str] = set()
    for name, anim in anims.items():
        if not isinstance(anim, dict):
            errors.append(f"{label}: animation '{name}' must be an object")
            continue
        sheet = anim.get("sheet")
        check(isinstance(sheet, str) and sheet.endswith(".png"), f"{label}: animation '{name}' has no PNG sheet")
        if not isinstance(sheet, str):
            continue
        used_sheets.add(sheet)
        data, sheet_label = png_lookup(sheet)
        if data is None:
            errors.append(f"{label}: animation '{name}' references missing sheet {sheet}")
            continue
        info = png_info(data, sheet_label)
        fw, fh = anim.get("frameW"), anim.get("frameH")
        cols = anim.get("cols")
        anim_frames = anim.get("frames") or []
        check(fw == 200 and fh == 200, f"{label}: animation '{name}' frames must be 200x200")
        check(isinstance(cols, int) and cols > 0, f"{label}: animation '{name}' has invalid cols")
        check(bool(anim_frames), f"{label}: animation '{name}' has no frames")
        total_frames += len(anim_frames)
        if info and isinstance(fw, int) and isinstance(fh, int) and isinstance(cols, int):
            rows = max(1, len(anim_frames) // cols + (1 if len(anim_frames) % cols else 0))
            max_idx = max((int(f.get("i", 0)) for f in anim_frames if isinstance(f, dict)), default=0)
            needed_rows = max_idx // cols + 1
            check(info[0] == fw * cols, f"{label}: sheet {sheet} width {info[0]} != {fw * cols}")
            check(info[0] <= 4096 and info[1] <= 4096, f"{label}: sheet {sheet} exceeds 4096 px")
            check(info[1] >= fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} too small for {needed_rows} rows of {fh}px")
            check(info[1] == fh * rows or info[1] == fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} does not match its grid")
        for idx, frame in enumerate(anim_frames):
            if not isinstance(frame, dict):
                errors.append(f"{label}: animation '{name}' frame {idx} must be an object")
                continue
            i = frame.get("i")
            ms = frame.get("ms")
            check(isinstance(i, int) and i >= 0, f"{label}: animation '{name}' frame {idx} bad index")
            check(isinstance(ms, int) and 0 < ms <= 5000, f"{label}: animation '{name}' frame {idx} bad duration")
            if isinstance(i, int) and isinstance(cols, int) and isinstance(info, tuple) and fh:
                check(i < cols * (info[1] // fh), f"{label}: animation '{name}' frame {idx} index out of sheet")

    check(total_frames == EXPECTED_FRAMES,
          f"{label}: expected {EXPECTED_FRAMES} frames, found {total_frames}")
    check(len(used_sheets) == EXPECTED_ANIMATIONS,
          f"{label}: expected {EXPECTED_ANIMATIONS} PNG sheets, found {len(used_sheets)}")

    # states / reactions / form transformations
    states = pack.get("states") or {}
    for state in REQUIRED_STATES:
        check(state in states, f"{label}: missing state '{state}'")
        for anim_name in states.get(state) or []:
            check(anim_name in anims, f"{label}: state '{state}' references missing animation '{anim_name}'")
    reactions = pack.get("reactions") or {}
    for r in REQUIRED_REACTIONS:
        check(r in reactions, f"{label}: missing reaction '{r}'")
    for r in ["tapLeft", "tapRight", "tickle"]:
        picks = reactions.get(r) or []
        check(len(picks) == len(EXPECTED_ALIENS),
              f"{label}: reaction '{r}' must list all {len(EXPECTED_ALIENS)} transformations")
        check(set(picks) == set(EXPECTED_ALIENS), f"{label}: reaction '{r}' transformations differ from expected roster")
        check(len(set(picks)) == len(picks), f"{label}: reaction '{r}' has duplicate transformations")
    for anim_name, alien in EXPECTED_ALIENS.items():
        check(anim_name in anims, f"{label}: missing transformation animation '{anim_name}' ({alien})")
        check((anims.get(anim_name) or {}).get("loop") is False,
              f"{label}: '{anim_name}' should be a one-shot animation")
        frames = (anims.get(anim_name) or {}).get("frames") or []
        check(len(frames) == 8, f"{label}: '{anim_name}' should have 8 steps")
        steps = [f.get("ms") for f in frames if isinstance(f, dict)]
        check(steps == TRANSFORM_MS, f"{label}: '{anim_name}' has unexpected timing")
        indices = [f.get("i") for f in frames if isinstance(f, dict)]
        check(indices == [0, 1, 2, 3, 4, 5, 4, 5], f"{label}: '{anim_name}' has unexpected 8-step frame sequence")

    check("special" in anims, f"{label}: missing 'special' montage animation")
    special_anim = anims.get("special") or {}
    check(special_anim.get("loop") is False, f"{label}: 'special' should be a one-shot animation")
    check(len(special_anim.get("frames") or []) == EXPECTED_SPECIAL_FRAMES,
          f"{label}: special montage should be {EXPECTED_SPECIAL_FRAMES} frames for all {len(EXPECTED_ALIENS)} forms")
    antigem = pack.get("antigem") or {}
    special = antigem.get("special") or {}
    check(special.get("anim") == "special", f"{label}: antigem.special.anim must be 'special'")
    check(special.get("name") == "Albedo Time!", f"{label}: antigem.special.name must be 'Albedo Time!'")
    check(special.get("line") == "It's Albedo Time!", f"{label}: antigem.special.line must be \"It's Albedo Time!\"")
    events = antigem.get("events") or {}
    for anim_name, alien in EXPECTED_ALIENS.items():
        evs = events.get(anim_name) or []
        check(bool(evs), f"{label}: missing event bubble for '{anim_name}'")
        if evs:
            check(evs[0].get("say") == alien + "!",
                  f"{label}: event say for '{anim_name}' should be '{alien}!'")
            check(evs[0].get("frame") == 3, f"{label}: event for '{anim_name}' should fire on frame 3")
    check(bool(events.get("special")), f"{label}: missing event for 'special'")
    check(bool(events.get("waking")), f"{label}: missing event for 'waking'")
    lines = antigem.get("lines") or {}
    for key in ["hello", "work", "done", "error", "wake", "special", "name"]:
        check(bool(lines.get(key)), f"{label}: missing antigem.lines.{key}")
    for key in antigem.get("looks") or []:
        check(isinstance(key, dict) and key.get("name"), f"{label}: invalid antigem.looks entry")
    moves = antigem.get("moves") or {}
    for move in ["dance", "eat", "wave", "hop", "spin", "look", "love", "happy", "surprised", "dizzy", "angry", "special"]:
        check(move in moves and moves[move] in anims, f"{label}: missing move '{move}'")
    bonus = pack.get("bonus") or {}
    check((bonus.get("waking") or {}).get("anims") == ["waking"], f"{label}: waking bonus should play the waking animation")
    check((pack.get("timings") or {}).get("wakeMs") == 4500, f"{label}: wakeMs should be 4500")
    return used_sheets


def validate_zip_and_pack() -> None:
    pack_path = PACK_DIR / "pack.json"
    if not check(pack_path.is_file(), "pets/albedoalienforce/pack/pack.json: missing"):
        return
    try:
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"pack.json: invalid JSON: {exc}")
        return

    disk_files = {p.name for p in PACK_DIR.iterdir() if p.is_file()}
    check("pack.json" in disk_files, "pack directory: pack.json missing")

    def disk_lookup(name: str):
        p = PACK_DIR / name
        if not p.is_file():
            return None, f"pets/albedoalienforce/pack/{name}"
        return p.read_bytes(), f"pets/albedoalienforce/pack/{name}"

    used = validate_pack(pack, "pack.json", disk_lookup)
    if isinstance(used, set):
        missing_sheets = sorted(s for s in used if s not in disk_files)
        if missing_sheets:
            errors.append(f"pack directory: missing sheets {missing_sheets}")
        extra_files = sorted(disk_files - used - {"pack.json"})
        if extra_files:
            warnings.append(f"pack directory: unused files {extra_files}")

    # --- zip ---
    if not DIST_ZIP.is_file():
        return
    try:
        with zipfile.ZipFile(DIST_ZIP) as zf:
            bad = zf.testzip()
            check(bad is None, f"dist/albedoalienforce.zip: corrupt entry {bad}")
            names = zf.namelist()
            check(len(names) == len(set(names)), "dist/albedoalienforce.zip: duplicate entries")
            for name in names:
                check(not name.startswith("/") and ".." not in Path(name).parts and "\\" not in name,
                      f"dist/albedoalienforce.zip: unsafe path {name}")
            check("pack.json" in names, "dist/albedoalienforce.zip: pack.json missing")
            check(set(names) == disk_files, "dist/albedoalienforce.zip: entries differ from pets/albedoalienforce/pack files")
            if "pack.json" in names:
                zip_pack_bytes = zf.read("pack.json")
                check(zip_pack_bytes == pack_path.read_bytes(),
                      "dist/albedoalienforce.zip: pack.json differs from pets/albedoalienforce/pack/pack.json")
                try:
                    zip_pack = json.loads(zip_pack_bytes.decode("utf-8"))

                    def zip_lookup(name: str):
                        if name not in names:
                            return None, f"dist/albedoalienforce.zip!{name}"
                        return zf.read(name), f"dist/albedoalienforce.zip!{name}"

                    validate_pack(zip_pack, "dist/albedoalienforce.zip", zip_lookup)
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"dist/albedoalienforce.zip: invalid pack.json: {exc}")
    except zipfile.BadZipFile as exc:
        errors.append(f"dist/albedoalienforce.zip: not a valid zip file: {exc}")


def validate_docs() -> None:
    for rel in ["README.md", "NOTICE.md", "LICENSE-CODE", "CHANGELOG.md", "index.json"]:
        p = ROOT / rel
        check(p.is_file() and p.stat().st_size > 100, f"{rel}: missing or empty")
    docs = ROOT / "docs"
    for rel in DOC_ASSETS:
        p = docs / rel
        if not check(p.is_file() and p.stat().st_size > 0, f"docs/{rel}: missing or empty"):
            continue
        if rel.endswith(".png"):
            info = png_info(p.read_bytes(), f"docs/{rel}")
            if info and rel.startswith("aliens/"):
                check(info == (320, 360), f"docs/{rel}: unexpected card dimensions {info[0]}x{info[1]}")
    social = docs / "social-preview.png"
    if social.is_file():
        check(social.stat().st_size < 1_000_000, "docs/social-preview.png: must be under 1 MB for GitHub")
        check(png_info(social.read_bytes(), "docs/social-preview.png") == (1280, 640),
              "docs/social-preview.png: expected 1280x640")
    demo = docs / "demo.gif"
    if demo.is_file():
        data = demo.read_bytes()
        check(data[:6] in (b"GIF87a", b"GIF89a"), "docs/demo.gif: not a GIF file")
        check(len(data) < 10_000_000, "docs/demo.gif: larger than 10 MB (README will not render it)")
    banner = docs / "banner.png"
    if banner.is_file():
        check(png_info(banner.read_bytes(), "docs/banner.png") == (1280, 520),
              "docs/banner.png: expected 1280x520")
    grid = docs / "aliens-grid.png"
    if grid.is_file():
        check(png_info(grid.read_bytes(), "docs/aliens-grid.png") is not None,
              "docs/aliens-grid.png: invalid PNG")
    favicon = docs / "favicon.svg"
    if favicon.is_file():
        check("<svg" in favicon.read_text(encoding="utf-8"), "docs/favicon.svg: not an SVG")
    html = docs / "index.html"
    if html.is_file():
        text = html.read_text(encoding="utf-8")
        for needle in [
            "demo.gif", "aliens/swampfire.png", "aliens/ultimatehumungousaur.png", "aliens/goop.png",
            f"https://github.com/{REPO_SLUG}",
            "https://rdnrdev.github.io/alienforce-albedo-pet/",
            "releases/download/v1.0.0/albedoalienforce.zip",
            "albedoalienforce.zip.sha256",
            EXPECTED_ZIP_SHA,
            "10 forms Albedo uses",
            "Albedo Time!",
            "Ultimate Humungousaur",
            "off-screen",
            "36 animations",
            "185 frames",
        ]:
            check(needle in text, f"docs/index.html: expected to reference {needle}")
        check("</html>" in text.lower(), "docs/index.html: missing closing <html>")
        check(text.count('<figure class="alien') == len(ALIEN_SLUGS),
              f"docs/index.html: expected {len(ALIEN_SLUGS)} gallery cards")
        for slug in ALIEN_SLUGS:
            check(f'aliens/{slug}.png' in text, f"docs/index.html: missing gallery card aliens/{slug}.png")
        for slug in EXCLUDED_ALIENS.values():
            check(f'aliens/{slug}.png' not in text, f"docs/index.html: excluded form still referenced: aliens/{slug}.png")
        for old in ["omnitrix-pet", "ultimatrix-pet", "alienforce-pet", "wiuaahq", "v1.3.0", "v1.2.0",
                    "14 Alien Force forms", "39 animations", "173 frames", "Hero Time! special"]:
            check(old not in text, f"docs/index.html: still references old string '{old}'")
    readme = ROOT / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        body = text.split("## Changelog & version")[0]
        for old in ["omnitrix-pet", "ultimatrix-pet", "alienforce-pet", "wiuaahq", "v1.3.0", "v1.2.0"]:
            check(old not in body, f"README.md: still references old string '{old}'")
        for needle in [
            f"https://github.com/{REPO_SLUG}",
            "https://rdnrdev.github.io/alienforce-albedo-pet/",
            "releases/download/v1.0.0/albedoalienforce.zip",
            EXPECTED_ZIP_SHA,
            "10 forms Albedo uses",
            "36 animations",
            "185 frames",
            "recalibrated Omnitrix",
            "Albedo Time!",
            "off-screen",
            "Negative_Ultimate_Humungousaur.png",
        ]:
            check(needle in text, f"README.md: expected to reference {needle}")
        for slug in ALIEN_SLUGS:
            check(f"docs/aliens/{slug}.png" in text, f"README.md: missing link docs/aliens/{slug}.png")
        for slug in EXCLUDED_ALIENS.values():
            check(f"docs/aliens/{slug}.png" not in text, f"README.md: excluded form still linked: docs/aliens/{slug}.png")
    for rel in ["NOTICE.md", "CHANGELOG.md"]:
        p = ROOT / rel
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            for old in ["omnitrix-pet", "ultimatrix-pet", "alienforce-pet", "wiuaahq"]:
                check(old not in text, f"{rel}: still references old string '{old}'")
    notice = ROOT / "NOTICE.md"
    if notice.is_file():
        text = notice.read_text(encoding="utf-8")
        check("Recalibrated_Omnitrix" in text, "NOTICE.md: missing watch artwork credit")
        check(f"https://github.com/{REPO_SLUG}" in text, "NOTICE.md: missing repository link")
        for form in EXPECTED_ALIENS.values():
            check(f"[{form}]" in text, f"NOTICE.md: missing credit entry for {form}")
        check(len([ln for ln in text.splitlines() if ln.startswith("- [")]) == 1 + len(EXPECTED_ALIENS),
              "NOTICE.md: expected watch credit plus one credit line per form")
        check("All 10 forms Albedo uses" in text, "NOTICE.md: missing 10-form artwork credit line")
        check("Negative_Ultimate_Humungousaur.png" in text, "NOTICE.md: missing Ultimate Humungousaur artwork credit")
        check("off-screen" in text, "NOTICE.md: missing Goop off-screen activation caveat")
        for bad in ["File:Negative_Diamondhead", "File:Negative_Swampfire", "File:Negative_Echo"]:
            check(bad not in text, f"NOTICE.md: must not credit non-official artwork {bad}")
    changelog = ROOT / "CHANGELOG.md"
    if changelog.is_file():
        text = changelog.read_text(encoding="utf-8")
        for needle in ["## [1.0.0]", "36 animations / 185 frames", "10 forms Albedo uses", "3,978,019",
                       EXPECTED_ZIP_SHA, "releases/tag/v1.0.0", "Goop", "off-screen", "Albedo Time!"]:
            check(needle in text, f"CHANGELOG.md: missing '{needle}'")
    check(not (ROOT / "LICENSE").exists(),
          "LICENSE: use LICENSE-CODE only (do not put a repo-wide MIT LICENSE over fan artwork)")
    check(len(list((docs / "aliens").glob("*.png"))) == len(ALIEN_SLUGS),
          f"docs/aliens: expected {len(ALIEN_SLUGS)} form cards")


def main() -> int:
    validate_store_and_index()
    validate_zip_and_pack()
    validate_docs()

    print("Alien Force Albedo Edition pet repository validation")
    print("----------------------------------------------------")
    if warnings:
        for w in warnings:
            print(f"warning: {w}")
    if errors:
        for e in errors:
            print(f"error: {e}")
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print(f"OK: store index, {EXPECTED_ANIMATIONS} animations / {EXPECTED_FRAMES} frames, "
          f"{len(EXPECTED_ALIENS)} forms, zip contents, checksum and docs assets are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
