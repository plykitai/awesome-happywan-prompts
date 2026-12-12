# 01 · Alibaba HappyWan & Prime: Official 5 Modes, Hard Limits & Credit Math

> **Last verified:** 2026-12-09 · Official sources: [AlibabaCloud-Official/HappyWan](https://github.com/AlibabaCloud-Official/HappyWan) and [Qwen Cloud](https://qwencloud.com/models/happywan). Workflow limits below describe the Plykit integration; execution uses the current Plykit quote.
> **Run interactively:** [Try Alibaba HappyWan on Plykit](https://plykit.ai/happy-wan?utm_source=github&utm_medium=guide&utm_campaign=awesome-happywan-prompts) · [中文攻略见 Plykit](https://plykit.ai/zh/posts/happywan-prompt-guide-2026?utm_source=github&utm_medium=guide&utm_campaign=awesome-happywan-prompts)

---

## 1. The 5 Endpoint Families (6 Creative Modes)

Alibaba HappyWan ships in two tiers — **HappyWan (Standard)** and **HappyWan Prime** — across 5 workflow modes covering 6 real-world production modes:

| Creative Mode | Plykit mode (`Standard` / `Prime`) | Output Duration | Aspect Ratio Options | Supported Inputs & Reference Caps |
|---|---|---:|---|---|
| **Text to Video (T2V)** | `text-to-video` | `2–45s` integer | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Prompt up to `25,000` characters |
| **Image to Video (I2V)** | `image-to-video` | `2–45s` integer | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | `start_image_url` (single anchor frame) |
| **First / Last Frame (FLF)** | `image-to-video` | `2–45s` integer | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Both `start_image_url` + `end_image_url` |
| **Reference to Video (R2V)** | `reference-to-video` | `2–45s` integer | `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Up to **70 total refs**: `<=50` images (`240–8000px`, aspect `<=8:1`), `<=10` videos (`<=45s` combined), `<=10` audios (`<=45s` combined) |
| **Video Edit** | `edit-video` | **Matches source** | **Matches source** (`adaptive`) | `1` source `video_url` + up to `50` images, `9` extra videos (combined `<=45s`), `10` audios |
| **Video Extend** | `extend-video` | `2–45s` extension | **Matches source** (`adaptive`) | `1` source `video_url` + up to `9` extra ref videos (combined `<=45s`) |

### Key Platform Details
- **Frame rate:** Fixed `24 fps` native cinema cadence.
- **Native synchronized audio (`audio: true` default):** Included at **0 extra credits** across all modes. Dialogue, foley, ambient room tone, and music cues generate in the same pass.
- **Inline reference syntax:** Reference attached assets explicitly using `@Image1`, `@Image2`, `@Video1`, `@Audio1` (or Chinese `@图1`, `@视频1`, `@音频1`) and state both **what to preserve** and **what to ignore** (e.g., studio grey backdrop or collage borders).

---

## 2. Historical Credit & Cost Examples (Standard vs. Prime)

Always prototype motion and blocking at **5s `480p`** or **5s `720p`** before scaling to 30–45s or `1080p`:

| Tier | Resolution | Output Rate | 5s Quote | 10s Quote | 30s Quote | 45s Quote | Input Ref Video Rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **HappyWan (Standard)** | `480p` | `36 cr/s` | `180 cr` | `360 cr` | `1,080 cr` | `1,620 cr` | `36 cr/s` (100%) |
| **HappyWan (Standard)** | `720p` (Default) | `72 cr/s` | `360 cr` | `720 cr` | `2,160 cr` | `3,240 cr` | `72 cr/s` (100%) |
| **HappyWan (Standard)** | `1080p` | `144 cr/s` | `720 cr` | `1,440 cr` | `4,320 cr` | `6,480 cr` | `144 cr/s` (100%) |
| **HappyWan Prime** | `480p` | `50 cr/s` | `250 cr` | `500 cr` | `1,500 cr` | `2,250 cr` | `30 cr/s` (60%) |
| **HappyWan Prime** | `720p` (Default) | `100 cr/s` | `500 cr` | `1,000 cr` | `3,000 cr` | `4,500 cr` | `60 cr/s` (60%) |
| **HappyWan Prime** | `1080p` | `200 cr/s` | `1,000 cr` | `2,000 cr` | `6,000 cr` | `9,000 cr` | `120 cr/s` (60%) |

### Billing Nuances That Save Real Budget
1. **Image & Audio references add `0 cr` extra.** Only **input video seconds** (in `reference-to-video`, `edit-video`, and `extend-video`) are metered alongside output seconds.
2. **Prime discounts input video by 40% (billed at 60% of output rate).** On heavy `edit-video` workflows with long source clips, compare Standard vs. Prime before submitting.
3. **Standard `480p` is strong enough for composition & text-lock verification.** In Plykit Lab tests, a 5s `480p` I2V run (`180 cr`) already validated exact serif packaging typography (`SOLSTICE N°04`) and caustic refraction before spending on `1080p`.

---

## 3. 中文速查要点

- **5 大端点全覆盖**：文生视频、图生/首尾帧、多模态参考（最多 50 图 + 10 视频 + 10 音频 = 70 路参考）、视频编辑、视频续写，全系支持原生同步有声且**音频开关不额外加价**。
- **硬红线别踩**：提示词最长 `25,000` 字符；`Edit` 模式自动沿用原视频时长与画幅，不可硬传自定义时长；`Reference / Edit / Extend` 所有输入视频累计时长上限 `45 秒`。
- **省积分铁律**：先用 `480p`（`36 积分/秒`，5 秒仅 `180 积分`）或默认 `720p` 验运镜与锁字，确认过关后再切 `1080p` 或拉长到 `30–45 秒`。

## Current integration boundary / 当前集成边界

Edit and Extend source videos have a 30s server probe cap (Edit 30s); Edit inherits source duration/aspect. Extend accepts no image/audio references or aspect_ratio override. Historical credit examples are not a current quote: confirm the live quote before submission. See the installed SKILL.md for async_sla and audio_contract.
