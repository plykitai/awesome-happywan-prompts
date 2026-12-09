# Contributing to Awesome HappyWan Prompts / 贡献指南

Thank you for helping build the open, creator-credited knowledge base for **Alibaba HappyWan & HappyWan Prime**!

## How to Submit a Prompt / 如何投稿提示词

You can contribute in either of two ways:

1. **Quick Issue Submission (No Git required)**: Open a [Submit a HappyWan Prompt](.github/ISSUE_TEMPLATE/submit-prompt.yml) issue with the full prompt, mode, settings, and public source link.
2. **Pull Request (Fastest merge)**:
   - Add a new entry to `data/prompts.json` following the schema below.
   - Run the generator and validator locally:
     ```bash
     python3 scripts/build_readme.py
     python3 scripts/validate_entries.py
     ```
   - Open a PR against `main`. Maintainers verify PRs with `scripts/validate_entries.py` and `scripts/build_readme.py --check` (a ready-to-enable GitHub Actions template is included at `scripts/ci-validate.yml.example`).

## Entry Schema (`data/prompts.json`)

| Field | Required | Rules |
|---|---|---|
| `id` | Yes | Unique kebab-case slug (e.g., `solstice-perfume-i2v`) |
| `origin` | Yes | `"community"` or `"plykit-lab"` |
| `title_en` / `title_zh` | Yes | Concise, descriptive bilingual titles |
| `category` | Yes | One of: `ecommerce`, `cinematic`, `animation`, `scifi`, `talking-head`, `comedy-story`, `vfx-action`, `precision-edit` |
| `mode` | Yes | One of: `text-to-video`, `image-to-video`, `first-last-frame`, `reference-to-video`, `edit-video`, `extend-video` |
| `author` | Yes | `@handle` (for community posts) or `@plykitai` |
| `source_url` | Yes | Direct link to the original public post (e.g., `https://x.com/<handle>/status/<id>`) or Plykit Lab reference |
| `published_at` | Yes | ISO date (`YYYY-MM-DD`) |
| `duration_sec` | Yes | Numeric duration (`2–45` seconds) |
| `has_audio` | Yes | Boolean (`true` / `false`) |
| `prompt_lang` | Yes | ISO language code (`en`, `zh`, `ja`, `tr`, etc.) |
| `prompt_completeness` | Yes | `"full"` (we prioritize complete, reproducible prompts) |
| `prompt` | Yes | Full verbatim prompt text (`>= 50` chars) |
| `tags` | Yes | 2–5 short lowercase tags |

## Attribution & Takedown Policy / 署名与下架政策

- **Original Creators First**: Every community entry must credit the original `@author` and link straight to their public source post. Never copy third-party aggregator descriptions or hotlink third-party CDN assets.
- **24-Hour Takedown Guarantee**: If you are a creator and want your entry edited, re-credited, or removed, open a [Creator Edit / Takedown Request](.github/ISSUE_TEMPLATE/takedown-request.yml) issue or email `support@plykit.ai`. We process all verified creator requests within 24 hours.
