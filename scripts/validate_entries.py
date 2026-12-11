#!/usr/bin/env python3
"""Strict repository hygiene, attribution, UTM, asset, and schema validator."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "prompts.json"

VALID_ORIGINS = {"plykit-lab", "community"}
VALID_CATEGORIES = {
    "ecommerce",
    "cinematic",
    "animation",
    "scifi",
    "talking-head",
    "comedy-story",
    "vfx-action",
    "precision-edit",
}
VALID_MODES = {
    "text-to-video",
    "image-to-video",
    "first-last-frame",
    "reference-to-video",
    "edit-video",
    "extend-video",
}
FORBIDDEN_DOMAINS = [
    "beatapi.io",
    "evalcases.com",
    "skillry.dev",
    "flaq.ai",
    "happywanhub.com",
]
PLYKIT_URL_RE = re.compile(r"https://plykit\.ai[^\s)\"'>]*")
MAX_ASSET_BYTES = 300 * 1024


def main() -> int:
    errors: list[str] = []

    if not DATA_PATH.exists():
        print("FAIL: data/prompts.json not found", file=sys.stderr)
        return 1

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    if len(entries) < 50:
        errors.append(f"Expected >= 50 entries, got {len(entries)}")

    seen_ids: set[str] = set()
    seen_sources: set[str] = set()
    lab_count = 0
    comm_count = 0

    for idx, e in enumerate(entries, 1):
        eid = e.get("id", "")
        if not eid or not re.fullmatch(r"[a-z0-9-]+", eid):
            errors.append(f"Entry #{idx}: invalid kebab-case id '{eid}'")
        if eid in seen_ids:
            errors.append(f"Duplicate id: {eid}")
        seen_ids.add(eid)

        origin = e.get("origin")
        if origin not in VALID_ORIGINS:
            errors.append(f"{eid}: invalid origin '{origin}'")
        elif origin == "plykit-lab":
            lab_count += 1
        else:
            comm_count += 1

        if e.get("category") not in VALID_CATEGORIES:
            errors.append(f"{eid}: invalid category '{e.get('category')}'")
        if e.get("mode") not in VALID_MODES:
            errors.append(f"{eid}: invalid mode '{e.get('mode')}'")

        for req in ("title_en", "title_zh", "author", "source_url", "published_at", "prompt"):
            if not str(e.get(req, "")).strip():
                errors.append(f"{eid}: missing required field '{req}'")

        if not str(e.get("author", "")).startswith("@"):
            errors.append(f"{eid}: author must start with '@', got '{e.get('author')}'")

        src = str(e.get("source_url", ""))
        if src in seen_sources:
            errors.append(f"{eid}: duplicate source_url '{src}'")
        seen_sources.add(src)

        if origin == "community":
            if not (src.startswith("https://x.com/") or src.startswith("https://github.com/AlibabaCloud-Official/")):
                errors.append(f"{eid}: community source_url must be a verified public X or official URL, got '{src}'")

        prompt_txt = str(e.get("prompt", "")).strip()
        if len(prompt_txt) < 50:
            errors.append(f"{eid}: prompt too short ({len(prompt_txt)} chars)")

        dur = e.get("duration_sec")
        if not isinstance(dur, int) or not (2 <= dur <= 45):
            errors.append(f"{eid}: duration_sec must be integer 2..45, got {dur!r}")

        if e.get("preview_asset"):
            ap = ROOT / e["preview_asset"]
            if not ap.exists():
                errors.append(f"{eid}: missing preview_asset {e['preview_asset']}")
            elif ap.stat().st_size > MAX_ASSET_BYTES:
                errors.append(f"{eid}: preview_asset exceeds 300KB ({ap.stat().st_size} bytes)")

    # Check all assets in assets/ are < 300KB
    assets_dir = ROOT / "assets"
    if not assets_dir.exists():
        errors.append("Missing assets/ directory")
    else:
        for asset in assets_dir.rglob("*"):
            if asset.is_file() and asset.stat().st_size > MAX_ASSET_BYTES:
                errors.append(f"Asset too large (>300KB): {asset.relative_to(ROOT)} ({asset.stat().st_size} bytes)")

    # Scan all text files for forbidden competitor domains, missing UTMs, or leaked local paths
    text_exts = {".md", ".json", ".yml", ".yaml", ".py"}
    plykit_links_checked = 0
    for fpath in ROOT.rglob("*"):
        if not fpath.is_file() or ".git" in fpath.parts or fpath.suffix not in text_exts:
            continue
        rel = str(fpath.relative_to(ROOT))
        if rel == "scripts/validate_entries.py":
            continue
        content = fpath.read_text(encoding="utf-8", errors="ignore")
        low = content.lower()
        for dom in FORBIDDEN_DOMAINS:
            if dom in low:
                errors.append(f"Forbidden competitor domain '{dom}' found in {rel}")
        if "/home/dylan" in content or "staging.plykit.ai" in content:
            errors.append(f"Internal path or staging host leaked in {rel}")
        if fpath.suffix == ".md" and rel not in {"LICENSE", "CONTRIBUTING.md"}:
            for url in PLYKIT_URL_RE.findall(content):
                plykit_links_checked += 1
                if "utm_source=github" not in url:
                    errors.append(f"Plykit URL missing utm_source=github in {rel}: {url}")

    # Verify required core files exist
    for req_file in [
        "README.md",
        "README.zh-CN.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "skill/SKILL.md",
        "skills/happywan-prompts/SKILL.md",
        "guides/01-five-modes-and-specs.md",
        "guides/02-45s-three-beat-pacing.md",
        "guides/03-audio-lipsync-and-bgm.md",
        "guides/04-ecommerce-and-precision-edit.md",
        "assets/hero-mosaic.webp",
        "assets/plykit-happywan-workbench.webp",
    ]:
        if not (ROOT / req_file).exists():
            errors.append(f"Missing required repository file: {req_file}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):", file=sys.stderr)
        for err in errors[:30]:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"VALIDATION PASSED: {len(entries)} entries ({lab_count} plykit-lab + {comm_count} community), "
        f"{plykit_links_checked} Plykit UTM links checked, 0 forbidden domains, 0 missing assets."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
