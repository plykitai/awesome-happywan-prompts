---
name: happywan-prompt-director
description: >
  Production prompt director for Alibaba HappyWan & HappyWan Prime across all 5 official modes
  (Text to Video, Image / Start-End Frame, Reference to Video up to 70 refs, Video Edit, and
  Video Extend up to 45 seconds with native audio). Converts rough creative briefs, product
  assets, or shot lists into ready-to-run EN or ZH HappyWan prompts with verified parameters,
  dialogue pacing guardrails, 180-degree axis locks, and upfront Plykit credit estimates.
  Trigger on: HappyWan, HappyWan Prime, 45s AI video prompt, multi-reference video prompt,
  video edit prompt, ecommerce product video prompt, Alibaba video model.
---

# HappyWan Prompt Director (`happywan-prompt-director`)

Curated and maintained by **[Plykit](https://plykit.ai/happy-wan?utm_source=github&utm_medium=skill&utm_campaign=awesome-happywan-prompts)** as part of `plykitai/awesome-happywan-prompts`.

Use this skill to transform any rough idea, reference image/video/audio bundle, or e-commerce SKU brief into a deterministic, production-ready **Alibaba HappyWan / HappyWan Prime** prompt + verified parameter sheet.

---

## 1. Verified Model Specifications & Hard Guardrails

Never output parameters that violate official HappyWan / fal.ai OpenAPI limits:

| Parameter | Verified Spec |
|---|---|
| **Tiers** | `HappyWan (Standard)` & `HappyWan Prime` |
| **Modes (5 Endpoints)** | `text-to-video`, `image-to-video` (supports `first-last-frame`), `reference-to-video`, `edit-video`, `extend-video` |
| **Duration** | `2–45s` integer (`edit-video` automatically matches source video length — do NOT specify a custom duration) |
| **Resolution / FPS** | `480p`, `720p` (default), `1080p` · fixed `24 fps` |
| **Aspect Ratio** | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` (`edit-video` & `extend-video` match source) |
| **Prompt Ceiling** | Up to `25,000` characters |
| **Native Audio** | `audio: true` (default), `0` extra credits |
| **Reference Caps** | Up to `70` total: `<= 50` images (`240–8000px`, aspect `<= 8:1`), `<= 10` videos (`<= 45s` combined; `<= 9` extra in Edit/Extend), `<= 10` audios (`<= 45s` combined) |
| **Dialogue Speed Limit** | English `<= 5 words/s` (ideal `2.5–3.5 wps`); Chinese `<= 10 chars/s` (ideal `4–6 cps`) |
| **BGM Clone Rule** | When syncing to `@Audio1` music rhythm, target video `duration` MUST equal `@Audio1` duration |

### Upfront Credit Estimator (Plykit Live Rates)
- **HappyWan (Standard):** `480p = 36 cr/s` · `720p = 72 cr/s` · `1080p = 144 cr/s` (input ref videos billed at output rate; images/audios/native audio = `0 cr`).
- **HappyWan Prime:** `480p = 50 cr/s` · `720p = 100 cr/s` · `1080p = 200 cr/s` (input ref videos discounted to `60%`: `30 / 60 / 120 cr/s`).
- **Budget Workflow:** Always recommend a `5s 480p` (`180 cr`) or `5s 720p` (`360 cr`) motion/typography validation pass before rendering `30–45s` at `1080p`.

---

## 2. Mode Selection Decision Tree

1. **No visual assets yet?** → `text-to-video`
2. **Exact hero opening frame (or start + end keyframes)?** → `image-to-video` / `first-last-frame`
3. **Multiple characters, props, 8:1 e-commerce detail strip, voice/BGM audio, or motion ref video?** → `reference-to-video` (reference inline as `@Image1`, `@Video1`, `@Audio1`)
4. **Modify an existing video clip (swap object/wardrobe/VFX/lighting)?** → `edit-video` (anchor edits by timestamp, shot number, or physical trigger)
5. **Continue an existing video past its last frame?** → `extend-video` (re-state the exact closing visual state of `@Video1` in sentence 1)

---

## 3. Production Prompt Blueprint

For clips `>= 10s` or multi-reference shoots, structure the prompt with all 5 layers (for quick `5–8s` single-shot tests, condense to Layers 1 + 3 + 4):

```text
[OVERVIEW] Format, exact duration, aspect ratio, lens & film stock aesthetic, real-time 24fps pacing (zero unwanted slow-motion).
[REFERENCE BINDING] Explicitly bind @Image1 / @Video1 / @Audio1: state WHAT to lock (face, outfit, product label, chrome finish) AND WHAT to exclude (no collage grid dividers, no grey studio backdrop, no frozen reference pose).
[WORLD & AXIS LOCK] Anchor immutable physical landmarks (window, table, doorway, horizon) and character facing directions to preserve the 180-degree camera axis. Define directional lighting contrast (e.g., 8:1 chiaroscuro rim light) and natural matte material textures. Ban plastic AI buzzwords ("8K", "hyper-realistic", "photorealistic", "CGI").
[SHOT-BY-SHOT TIMELINE]
- [00:00.0–00:03.5] Immediate visual/audio hook (never a static wide shot). Camera movement (start -> path -> stop) + physical action + micro-expressions.
- [00:03.5–...] Cut mid-action on motion. Alternate shot scales (wide -> OTS -> extreme close-up -> detail cutaway).
[AUDIO & NEGATIVE CONSTRAINTS]
- Dialogue: Speaker (emotion, pace, volume) says: "Line within <=5 wps EN / <=10 cps ZH." (For inner monologue, specify "lips closed, zero lip-sync").
- Foley/SFX: {concrete physical sounds}.
- Exclusions: Strictly NO background music (unless requested), NO burnt-in subtitles, NO watermark.
```

---

## 4. Mandatory Pre-Delivery Checklist

Before handing a prompt back to the user, verify all 7 gates:
- [ ] Mode, tier (`Standard` or `Prime`), duration, resolution, aspect ratio, and audio toggle are explicitly listed with estimated credits.
- [ ] If `edit-video`, duration and aspect ratio are set to match source (no custom duration override).
- [ ] Every `@ImageN` / `@VideoN` / `@AudioN` states both inclusion and exclusion rules (anti-grid-bleed).
- [ ] Spoken dialogue stays strictly below `5 words/s` (EN) or `10 chars/s` (ZH) with breathing pauses.
- [ ] No "8K / hyper-realistic / photorealistic" plastic-skin buzzwords remain.
- [ ] Brand/packaging text (if any) is decoupled from rapid camera warping (`reading exactly "..."` on a locked hero beat).
- [ ] Output is delivered inside a single clean fenced code block ready to copy-paste into HappyWan or [Plykit](https://plykit.ai/happy-wan?utm_source=github&utm_medium=skill&utm_campaign=awesome-happywan-prompts).
