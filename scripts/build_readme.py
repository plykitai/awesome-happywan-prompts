#!/usr/bin/env python3
"""Deterministic generator for prompts/*.md, README.md (EN), and README.zh-CN.md (ZH).

Usage:
  python3 scripts/build_readme.py          # Generate/update files
  python3 scripts/build_readme.py --check  # Fail if generated files differ from disk
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "prompts.json"
PROMPTS_DIR = ROOT / "prompts"

UTM_README = "utm_source=github&utm_medium=readme&utm_campaign=awesome-happywan-prompts"
UTM_PROMPT = "utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-happywan-prompts"

CATEGORY_META = [
    ("ecommerce", "E-Commerce & Commercial Ads", "电商广告与商品实拍"),
    ("vfx-action", "Action, Chases & Disaster VFX", "高燃动作、追逐与特效大片"),
    ("cinematic", "Cinematic One-Takes & Storytelling", "电影感一镜到底与叙事短片"),
    ("scifi", "Sci-Fi, Mechs & Creatures", "科幻、机甲与怪兽视效"),
    ("talking-head", "Dialogue, Lip-Sync & Interviews", "口播对口型、人物访谈与文戏"),
    ("comedy-story", "Comedy, Satire & Short Drama", "喜剧、反讽与竖屏短剧"),
    ("animation", "3D, Anime & Stylized Shorts", "3D、二次元与风格化动画"),
    ("precision-edit", "Precision Video Edit & Extend", "精准视频编辑与无缝续写"),
]


def truncate_oneline(text: str, limit: int = 110) -> str:
    clean = " ".join(text.replace("|", "\\|").split())
    return clean if len(clean) <= limit else clean[: limit - 1].rstrip() + "…"


def build_plykit_url(entry: dict, *, zh: bool = False, utm: str = UTM_README) -> str:
    base = "https://plykit.ai/zh/happy-wan/prompts" if zh else "https://plykit.ai/happy-wan/prompts"
    if entry.get("site_ready"):
        return f"{base}?prompt={entry['id']}&{utm}"
    return f"{base}?{utm}"


def render_prompt_file(entry: dict) -> str:
    run_url = build_plykit_url(entry, zh=False, utm=UTM_PROMPT)
    site_status = "Live in Plykit Gallery (`?prompt=` deep-link)" if entry.get("site_ready") else "Community Text Recipe (paste into Plykit HappyWan Studio)"
    origin_badge = "Plykit Lab Verified Recipe" if entry["origin"] == "plykit-lab" else f"Community Creator ({entry['author']})"
    lines = [
        f"# {entry['title_en']}",
        f"> **{entry['title_zh']}**",
        "",
        f"[![Run on Plykit](https://img.shields.io/badge/Run_with_HappyWan-Plykit.ai-E04A26?style=for-the-badge)]({run_url})",
        "",
        "| Field | Value |",
        "|---|---|",
        f"| **ID** | `{entry['id']}` |",
        f"| **Origin** | {origin_badge} |",
        f"| **Gallery Status** | {site_status} |",
        f"| **Author / Credit** | [{entry['author']}]({entry['source_url']}) |",
        f"| **Mode** | `{entry['mode']}` |",
        f"| **Category** | `{entry['category']}` |",
        f"| **Duration / Aspect** | `{entry['duration_sec']}s` · `{entry.get('aspect', '16:9')}` · `{entry.get('resolution', '720p')}` |",
        f"| **Native Audio** | `{'On (0 extra cr)' if entry.get('has_audio', True) else 'Off'}` |",
        f"| **Language** | `{entry.get('prompt_lang', 'en')}` |",
        f"| **Published** | `{entry['published_at']}` |",
        f"| **Tags** | {', '.join(f'`{t}`' for t in entry.get('tags', []))} |",
    ]
    if entry.get("credit_quote"):
        lines.append(f"| **Plykit Credit Quote** | {entry['credit_quote']} |")
    lines.append("")

    if entry.get("preview_asset"):
        heading = "## Plykit Lab Verified Frame Strip" if entry["origin"] == "plykit-lab" and "posters/" not in entry["preview_asset"] else "## Visual Keyframe Poster"
        lines.extend([
            heading,
            "",
            f"[![{entry['title_en']}](../{entry['preview_asset']})]({run_url})",
            "",
        ])

    if entry.get("notes_en") or entry.get("notes_zh"):
        lines.extend([
            "## Production Notes / 实战要点",
            "",
        ])
        if entry.get("notes_en"):
            lines.append(f"- **EN:** {entry['notes_en']}")
        if entry.get("notes_zh"):
            lines.append(f"- **ZH:** {entry['notes_zh']}")
        lines.append("")

    lines.extend([
        "## Full Verbatim Prompt",
        "",
        "```text",
        entry["prompt"],
        "```",
        "",
        "---",
        "",
        f"- **Try interactively on Plykit:** [Run HappyWan ({entry['mode']}) →]({run_url})",
        f"- **Original Post / Credit:** [{entry['author']}]({entry['source_url']})",
        "- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.",
        "",
    ])
    return "\n".join(lines)


def render_readme_en(data: dict) -> str:
    entries = data["entries"]
    total = len(entries)
    lab_count = sum(1 for e in entries if e["origin"] == "plykit-lab")
    comm_count = total - lab_count
    updated = data["updated_at"]

    by_cat: dict[str, list[dict]] = {slug: [] for slug, _, _ in CATEGORY_META}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)

    parts = [
        f"<!-- AUTO-GENERATED BY scripts/build_readme.py ON {updated}. Edit data/prompts.json instead. -->",
        "",
        "# Awesome HappyWan Prompts",
        "",
        f"<p align=\"center\">",
        f"  <a href=\"https://plykit.ai/happy-wan/prompts?{UTM_README}\">",
        f"    <img src=\"assets/hero-mosaic.webp\" alt=\"Awesome HappyWan Prompts — 50 verified prompts, official 5-mode specs, Plykit Lab renders, and installable Agent Skill\" width=\"100%\" />",
        f"  </a>",
        f"</p>",
        "",
        "<p align=\"center\">",
        f"  <a href=\"README.md\"><strong>English</strong></a> · <a href=\"README.zh-CN.md\"><strong>简体中文</strong></a>",
        "</p>",
        "",
        "<p align=\"center\">",
        f"  <img src=\"https://img.shields.io/badge/Prompts-{total}_Verified-E04A26?style=flat-square\" alt=\"Prompts count\" />",
        "  <img src=\"https://img.shields.io/badge/Modes-All_5_Endpoints-111214?style=flat-square\" alt=\"All 5 Endpoints\" />",
        "  <img src=\"https://img.shields.io/badge/Agent_Skill-SKILL.md_Ready-10B981?style=flat-square\" alt=\"Agent Skill Ready\" />",
        "  <img src=\"https://img.shields.io/badge/License-MIT-blue?style=flat-square\" alt=\"MIT License\" />",
        "</p>",
        "",
        f"The open-source, creator-credited prompt library, production handbook, and installable AI Agent Skill for **Alibaba HappyWan & HappyWan Prime** (`2–45s`, `480p/720p/1080p`, native synchronized audio, up to `70` multi-modal references across all 5 endpoints).",
        "",
        f"**[▶ Browse Interactive Prompts & Run HappyWan on Plykit](https://plykit.ai/happy-wan/prompts?{UTM_README})** · **[📖 Read the 2026 HappyWan Complete Guide](https://plykit.ai/posts/happywan-prompt-guide-2026?{UTM_README})** · **[🤖 Install Agent Skill](#installable-ai-agent-skill)**",
        "",
        f"- **{total} verified full prompts** in [`prompts/`](prompts/) and machine-readable [`data/prompts.json`](data/prompts.json) (**{lab_count} Plykit Lab production recipes** + **{comm_count} verified community creator prompts**)",
        "- **100% creator-credited**: every community prompt links straight to the creator's original public post with a 24h takedown SLA",
        "- **Truth-synced parameters**: all 5 modes, 70-reference caps, dialogue ceilings, and Standard vs. Prime credit quotes verified against official fal.ai OpenAPI schemas",
        f"- **Latest update ({updated}):** Added visual posters (`assets/posters/`), unified `?prompt=<id>` gallery links for all 24 live site recipes (0 broken `#id` anchors on the 26 community text recipes), and standardized Agent Skill path at `skills/happywan-prompts/SKILL.md`",
        "",
        "---",
        "",
        "## Table of Contents",
        "",
        "- [Plykit Lab Verified Visual Showcase](#plykit-lab-verified-visual-showcase)",
        "- [Official 5 Modes & Credit Quick Reference](#official-5-modes--credit-quick-reference)",
        "- [Production Guides](#production-guides)",
        "- [Installable AI Agent Skill](#installable-ai-agent-skill)",
        "- [Curated Prompt Library (50 Verified Entries)](#curated-prompt-library)",
    ]
    for slug, title_en, _ in CATEGORY_META:
        cnt = len(by_cat.get(slug, []))
        if cnt:
            anchor = title_en.lower().replace("&", "").replace(",", "").replace(" ", "-")
            while "--" in anchor:
                anchor = anchor.replace("--", "-")
            parts.append(f"  - [{title_en}](#{anchor}) ({cnt})")
    parts.extend([
        "- [Credits, Licensing & 24h Takedown](#credits-licensing--24h-takedown)",
        "",
        "---",
        "",
        "## Plykit Lab Verified Visual Showcase",
        "",
        "All strips below are **100% original renders generated in Plykit Lab** on Alibaba HappyWan — showing real frame progression, typography lock, and exact credit quotes:",
        "",
        f"### 1. Luxury Perfume Typography Lock — `I2V` · `5s` · `480p` · `180 credits` ([Prompt](prompts/plykit-solstice-perfume-i2v.md) · [Try on Plykit](https://plykit.ai/happy-wan/prompts?prompt=plykit-solstice-perfume-i2v&{UTM_README}))",
        "![Plykit Lab HappyWan I2V Typography Lock](assets/plykit-lab-perfume-i2v.webp)",
        "",
        f"### 2. 3-Shot Luxury Commercial Speed-Ramp — `R2V` · `10s` · `480p` · `360 credits` ([Prompt](prompts/plykit-solstice-perfume-r2v-montage.md) · [Try on Plykit](https://plykit.ai/happy-wan/prompts?prompt=plykit-solstice-perfume-r2v-montage&{UTM_README}))",
        "![Plykit Lab HappyWan R2V 3-Shot Montage](assets/plykit-lab-t2.webp)",
        "",
        f"### 3. 3-Reference Salt Flats Jet Streamliner — `R2V` · `10s` · `480p` · `360 credits` ([Prompt](prompts/plykit-saltflats-3ref-streamliner.md) · [Try on Plykit](https://plykit.ai/happy-wan/prompts?prompt=plykit-saltflats-3ref-streamliner&{UTM_README}))",
        "![Plykit Lab HappyWan 3-Reference Multi-Modal](assets/plykit-lab-t3.webp)",
        "",
        f"<a href=\"https://plykit.ai/happy-wan?{UTM_README}\"><img src=\"assets/plykit-happywan-workbench.webp\" alt=\"Run Alibaba HappyWan and HappyWan Prime across all 5 endpoints on Plykit\" width=\"100%\" /></a>",
        "",
        "---",
        "",
        "## Official 5 Modes & Credit Quick Reference",
        "",
        "| Mode | Endpoint (`Standard` / `Prime`) | Duration | Aspect Ratios | References & Billing Notes |",
        "|---|---|---:|---|---|",
        "| **Text to Video** | `alibaba/happy-wan[/prime]/text-to-video` | `2–45s` | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Prompt `<= 25,000` chars · Native audio `0 cr` extra |",
        "| **Image / Start-End Frame** | `alibaba/happy-wan[/prime]/image-to-video` | `2–45s` | Same 7 ratios | `start_image_url` + optional `end_image_url` |",
        "| **Reference to Video** | `alibaba/happy-wan[/prime]/reference-to-video` | `2–45s` | Same 7 ratios | Up to `50` images (`<=8:1`), `10` videos (`<=45s`), `10` audios (`<=45s`) |",
        "| **Video Edit** | `alibaba/happy-wan[/prime]/edit-video` | Matches source | Matches source | `1` source video + up to `50` imgs, `9` vids, `10` audios |",
        "| **Video Extend** | `alibaba/happy-wan[/prime]/extend-video` | `2–45s` ext | Matches source | `1` source video + up to `9` ref vids (combined `<=45s`) |",
        "",
        "- **HappyWan (Standard) Credits on Plykit:** `480p = 36 cr/s` (`5s = 180 cr`) · `720p = 72 cr/s` (`5s = 360 cr`) · `1080p = 144 cr/s` (`5s = 720 cr`).",
        "- **HappyWan Prime Credits on Plykit:** `480p = 50 cr/s` (`5s = 250 cr`) · `720p = 100 cr/s` (`5s = 500 cr`) · `1080p = 200 cr/s` (`5s = 1,000 cr`) · Input ref videos discounted to **60%** (`30 / 60 / 120 cr/s`).",
        "- **Hard Craft Ceilings:** English dialogue `<= 5 words/s` · Chinese dialogue `<= 10 chars/s` · BGM clone requires video duration == `@Audio1` duration.",
        "",
        "---",
        "",
        "## Production Guides",
        "",
        "1. **[01 · Official 5 Modes, Hard Limits & Credit Math](guides/01-five-modes-and-specs.md)** — Complete Standard vs. Prime specs, 70-ref caps, and budget prototyping rules.",
        "2. **[02 · Mastering 45-Second Single-Pass Cinema & Pacing](guides/02-45s-three-beat-pacing.md)** — `1+3+1` beat map, 180° landmark axis lock, anti-slow-motion contrast, and anti-grid-bleed.",
        "3. **[03 · Native Audio, Lip-Sync Ceilings & BGM Cloning](guides/03-audio-lipsync-and-bgm.md)** — `<= 5 wps` EN / `<= 10 cps` ZH guardrails, three-track notation, inner monologue syntax, and silence cutoffs.",
        "4. **[04 · E-Commerce Commercials, 8:1 Detail Strips & Precision Edit](guides/04-ecommerce-and-precision-edit.md)** — Packaging typography lock, `8:1` detail-page ads, and timestamped `edit-video` / `extend-video`.",
        "",
        "---",
        "",
        "## Installable AI Agent Skill",
        "",
        "Turn Claude Code, Codex, Cursor, or OpenClaw into a **HappyWan Prompt Director** that enforces every official limit, dialogue ceiling, and upfront credit estimate automatically:",
        "",
        "```bash",
        "# Install directly via skills CLI (Claude Code / Codex / Cursor / OpenClaw)",
        "npx skills add plykitai/awesome-happywan-prompts",
        "```",
        "",
        "Or copy [`skills/happywan-prompts/SKILL.md`](skills/happywan-prompts/SKILL.md) (legacy alias [`skill/SKILL.md`](skill/SKILL.md)) directly into your agent's skills directory. Structured data for programmatic pipelines is available in [`data/prompts.json`](data/prompts.json).",
        "",
        "---",
        "",
        "## Curated Prompt Library",
        "",
    ])

    for slug, title_en, _ in CATEGORY_META:
        items = by_cat.get(slug, [])
        if not items:
            continue
        parts.extend([
            f"### {title_en}",
            "",
            "| Prompt & Preview Snippet | Mode & Specs | Author / Source | Actions |",
            "|---|---|---|---|",
        ])
        for e in items:
            badge = "🧪 **Plykit Lab**" if e["origin"] == "plykit-lab" else f"[{e['author']}]({e['source_url']})"
            snippet = truncate_oneline(e["prompt"], 95)
            specs = f"`{e['mode']}` · `{e['duration_sec']}s` · `{e.get('aspect', '16:9')}`"
            run_url = build_plykit_url(e, zh=False, utm=UTM_README)
            run_label = "▶ Watch & Run" if e.get("site_ready") else "Try in Studio →"
            thumb = f"<br><a href=\"{run_url}\"><img src=\"{e['preview_asset']}\" width=\"160\" alt=\"{e['title_en']}\" /></a>" if e.get("preview_asset") else ""
            parts.append(
                f"| **[{e['title_en']}](prompts/{e['id']}.md)**{thumb}<br><sub>{snippet}</sub> | {specs} | {badge} | [Prompt](prompts/{e['id']}.md) · [{run_label}]({run_url}) |"
            )
        parts.append("")

    parts.extend([
        "---",
        "",
        "## Credits, Licensing & 24h Takedown",
        "",
        "- **Creator Ownership:** Every community prompt in this repository belongs to its original creator, credited by handle and linked directly to the original public post.",
        "- **24-Hour Takedown / Edit SLA:** If you are a creator and want any entry updated, re-credited, or removed, [open a Takedown Request issue](.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.",
        "- **Contribute:** Have a great HappyWan or HappyWan Prime prompt? See [CONTRIBUTING.md](CONTRIBUTING.md) or [submit via Issue](.github/ISSUE_TEMPLATE/submit-prompt.yml).",
        f"- **Independent Platform Notice:** Curated by [Plykit](https://plykit.ai?{UTM_README}), an independent multi-model AI creative platform. Not affiliated with Alibaba Group.",
        "",
    ])
    return "\n".join(parts)


def render_readme_zh(data: dict) -> str:
    entries = data["entries"]
    total = len(entries)
    lab_count = sum(1 for e in entries if e["origin"] == "plykit-lab")
    comm_count = total - lab_count
    updated = data["updated_at"]

    by_cat: dict[str, list[dict]] = {slug: [] for slug, _, _ in CATEGORY_META}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)

    parts = [
        f"<!-- AUTO-GENERATED BY scripts/build_readme.py ON {updated}. Edit data/prompts.json instead. -->",
        "",
        "# Awesome HappyWan Prompts · Alibaba HappyWan 提示词库、实战手册与 Agent Skill",
        "",
        "<p align=\"center\">",
        f"  <a href=\"https://plykit.ai/zh/happy-wan/prompts?{UTM_README}\">",
        "    <img src=\"assets/hero-mosaic.webp\" alt=\"Awesome HappyWan Prompts — 50 条实测提示词、官方 5 模式硬规格与可安装 Agent Skill\" width=\"100%\" />",
        "  </a>",
        "</p>",
        "",
        "<p align=\"center\">",
        "  <a href=\"README.md\"><strong>English</strong></a> · <a href=\"README.zh-CN.md\"><strong>简体中文</strong></a>",
        "</p>",
        "",
        f"面向 **Alibaba HappyWan 与 HappyWan Prime**（2–45 秒单遍直出、480p/720p/1080p、原生同步音频、最多 70 路图/视/音全模态参考）的开源提示词聚合库、硬核实战手册与可安装 AI Agent Skill。",
        "",
        f"**[▶ 在 Plykit 站内浏览并一键运行 HappyWan](https://plykit.ai/zh/happy-wan/prompts?{UTM_README})** · **[📖 阅读 2026 HappyWan 终极中文攻略](https://plykit.ai/zh/posts/happywan-prompt-guide-2026?{UTM_README})** · **[🤖 安装 Agent Skill](#可安装-ai-agent-技能)**",
        "",
        f"- **共收录 {total} 条完整可复用提示词**（存放于 [`prompts/`](prompts/) 与机器可读 [`data/prompts.json`](data/prompts.json)）：包含 **{lab_count} 套 Plykit Lab 原创实测商用配方** + **{comm_count} 条独立核验的社区创作者原帖提示词**。",
        "- **100% 原作者署名 + 24 小时下架保障**：所有社区案例均直链原帖并标明 `@作者`，严禁盗链竞品资源。",
        "- **参数与积分真相源同步**：全量 5 端点限制、70 路参考上限、口播语速死线与 Standard / Prime 明码积分全部对齐官方 OpenAPI。",
        f"- **最近更新（{updated}）：** 补齐 `assets/posters/` 轻量关键帧海报、为 24 条已上架配方统一 `?prompt=<id>` 精准深链（彻底消除 26 条社区文本配方的悬空 `#id` 锚点），并新增标准路径 `skills/happywan-prompts/SKILL.md`。",
        "",
        "---",
        "",
        "## Plykit Lab 实拍验证展示（100% 自有产权）",
        "",
        f"### 1. 顶奢香水瓶身锁字微距 — `I2V` · `5s` · `480p` · `180 积分`（[查看提示词](prompts/plykit-solstice-perfume-i2v.md) · [在 Plykit 运行](https://plykit.ai/zh/happy-wan/prompts?prompt=plykit-solstice-perfume-i2v&{UTM_README})）",
        "![Plykit Lab HappyWan I2V 锁字实拍](assets/plykit-lab-perfume-i2v.webp)",
        "",
        f"### 2. 三镜顶奢商业变速蒙太奇 — `R2V` · `10s` · `480p` · `360 积分`（[查看提示词](prompts/plykit-solstice-perfume-r2v-montage.md) · [在 Plykit 运行](https://plykit.ai/zh/happy-wan/prompts?prompt=plykit-solstice-perfume-r2v-montage&{UTM_README})）",
        "![Plykit Lab HappyWan R2V 三镜蒙太奇](assets/plykit-lab-t2.webp)",
        "",
        f"### 3. 盐湖三图多参考喷气车大片 — `R2V` · `10s` · `480p` · `360 积分`（[查看提示词](prompts/plykit-saltflats-3ref-streamliner.md) · [在 Plykit 运行](https://plykit.ai/zh/happy-wan/prompts?prompt=plykit-saltflats-3ref-streamliner&{UTM_README})）",
        "![Plykit Lab HappyWan 三参考多模态实拍](assets/plykit-lab-t3.webp)",
        "",
        "---",
        "",
        "## 官方 5 大模式与 Plykit 积分速查",
        "",
        "| 创作模式 | 端点（Standard / Prime） | 输出时长 | 支持画幅 | 参考素材与计费要点 |",
        "|---|---|---:|---|---|",
        "| **文生视频 (T2V)** | `alibaba/happy-wan[/prime]/text-to-video` | `2–45 秒` | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | 提示词最长 `25,000` 字符 · 原生音频不额外加价 |",
        "| **图生 / 首尾帧** | `alibaba/happy-wan[/prime]/image-to-video` | `2–45 秒` | 同上 7 种画幅 | 支持单首帧或首尾双帧过渡 |",
        "| **多模态参考 (R2V)** | `alibaba/happy-wan[/prime]/reference-to-video` | `2–45 秒` | 同上 7 种画幅 | 最多 `50` 图（支持 `8:1` 长图）+ `10` 视频 + `10` 音频 |",
        "| **视频编辑 (Edit)** | `alibaba/happy-wan[/prime]/edit-video` | 沿用原片 | 沿用原片 | `1` 条原视频 + 最多 `50` 图 / `9` 视频 / `10` 音频 |",
        "| **视频续写 (Extend)** | `alibaba/happy-wan[/prime]/extend-video` | 续写 `2–45 秒` | 沿用原片 | `1` 条原视频 + 最多 `9` 条参考视频（总计 `<=45s`） |",
        "",
        "- **HappyWan Standard 积分：** `480p = 36 积分/秒`（5 秒 `180`）· `720p = 72 积分/秒`（5 秒 `360`）· `1080p = 144 积分/秒`（5 秒 `720`）。",
        "- **HappyWan Prime 积分：** `480p = 50 积分/秒` · `720p = 100 积分/秒` · `1080p = 200 积分/秒`；输入参考视频享 **6 折**（`30 / 60 / 120 积分/秒`）。",
        "- **硬核避坑红线：** 中文口播 `<= 10 字/秒`（文戏推荐 `4–6 字/秒`），英文 `<= 5 词/秒`；复刻参考 BGM 时视频时长必须等于参考音频时长。",
        "",
        "---",
        "",
        "## 四篇实战手册（中英对照要点）",
        "",
        "1. **[01 · 官方 5 模式硬规格与省积分账本](guides/01-five-modes-and-specs.md)**",
        "2. **[02 · 45 秒单遍长镜头节奏、180° 轴线锁定与防慢动作漂移](guides/02-45s-three-beat-pacing.md)**",
        "3. **[03 · 原生音画、口播语速上限、内心独白与 BGM 复刻](guides/03-audio-lipsync-and-bgm.md)**",
        "4. **[04 · 电商锁字微距、8:1 详情长图转广告与精准视频编辑](guides/04-ecommerce-and-precision-edit.md)**",
        "",
        "---",
        "",
        "## 可安装 AI Agent 技能",
        "",
        "一键安装到 Claude Code / Codex / Cursor / OpenClaw，让你的 Agent 自动按 HappyWan 官方硬规格出词并估算积分：",
        "",
        "```bash",
        "npx skills add plykitai/awesome-happywan-prompts",
        "```",
        "",
        "也可直接复制 [`skills/happywan-prompts/SKILL.md`](skills/happywan-prompts/SKILL.md)（兼容路径 [`skill/SKILL.md`](skill/SKILL.md)）或接入结构化数据 [`data/prompts.json`](data/prompts.json)。",
        "",
        "---",
        "",
        f"## 精选提示词库（共 {total} 条）",
        "",
    ]

    for slug, _, title_zh in CATEGORY_META:
        items = by_cat.get(slug, [])
        if not items:
            continue
        parts.extend([
            f"### {title_zh}",
            "",
            "| 标题与提示词预览 | 模式与参数 | 作者 / 来源 | 操作 |",
            "|---|---|---|---|",
        ])
        for e in items:
            badge = "🧪 **Plykit Lab**" if e["origin"] == "plykit-lab" else f"[{e['author']}]({e['source_url']})"
            snippet = truncate_oneline(e["prompt"], 88)
            specs = f"`{e['mode']}` · `{e['duration_sec']}s` · `{e.get('aspect', '16:9')}`"
            run_url = build_plykit_url(e, zh=True, utm=UTM_README)
            run_label = "▶ 看样片并运行" if e.get("site_ready") else "去工作台试跑 →"
            thumb = f"<br><a href=\"{run_url}\"><img src=\"{e['preview_asset']}\" width=\"160\" alt=\"{e['title_zh']}\" /></a>" if e.get("preview_asset") else ""
            parts.append(
                f"| **[{e['title_zh']}](prompts/{e['id']}.md)**{thumb}<br><sub>{snippet}</sub> | {specs} | {badge} | [完整提示词](prompts/{e['id']}.md) · [{run_label}]({run_url}) |"
            )
        parts.append("")

    parts.extend([
        "---",
        "",
        "## 署名声明与 24 小时下架通道",
        "",
        "- **版权归属：** 本仓库中所有社区公开提示词均归原作者所有，每条均标注 `@作者` 并直链原帖。",
        "- **24 小时极速下架：** 如你是原作者并希望修改署名或移除条目，请提交 [下架/修改 Issue](.github/ISSUE_TEMPLATE/takedown-request.yml) 或发邮件至 `support@plykit.ai`。",
        f"- **独立声明：** 本项目由独立多模型 AI 创作平台 [Plykit](https://plykit.ai/zh?{UTM_README}) 维护，与阿里巴巴集团无隶属关系。",
        "",
    ])
    return "\n".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Verify files on disk match generated output.")
    args = parser.parse_args()

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    expected: dict[Path, str] = {
        ROOT / "README.md": render_readme_en(data),
        ROOT / "README.zh-CN.md": render_readme_zh(data),
    }
    for entry in data["entries"]:
        expected[PROMPTS_DIR / f"{entry['id']}.md"] = render_prompt_file(entry)

    if args.check:
        stale = []
        for path, content in expected.items():
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        # Ensure no orphaned prompt files
        existing_prompts = {p.name for p in PROMPTS_DIR.glob("*.md")} if PROMPTS_DIR.exists() else set()
        expected_prompts = {f"{e['id']}.md" for e in data["entries"]}
        orphans = sorted(existing_prompts - expected_prompts)
        if stale or orphans:
            print(f"OUT OF SYNC: stale={stale}, orphans={orphans}", file=sys.stderr)
            return 1
        print(f"OK: {len(expected)} generated files are in sync with data/prompts.json.")
        return 0

    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    # Remove any orphaned prompt files
    expected_prompt_names = {f"{e['id']}.md" for e in data["entries"]}
    for p in PROMPTS_DIR.glob("*.md"):
        if p.name not in expected_prompt_names:
            p.unlink()

    for path, content in expected.items():
        path.write_text(content, encoding="utf-8")

    print(f"Generated {len(expected)} files ({len(data['entries'])} prompt cards + README.md + README.zh-CN.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
