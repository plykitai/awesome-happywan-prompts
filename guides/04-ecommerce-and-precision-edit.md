# 04 · E-Commerce Commercials, 8:1 Detail Strips & Precision Video Edit

> **Run interactively:** [Launch HappyWan on Plykit](https://plykit.ai/happy-wan?utm_source=github&utm_medium=guide&utm_campaign=awesome-happywan-prompts)

For brands, performance marketers, and e-commerce studios, HappyWan unlocks three workflows that were previously painful or impossible in short-clip AI video models: **label-locked luxury macro**, **`8:1` e-commerce detail-page-to-video**, and **timestamped precision `edit-video`**.

---

## 1. Verified Plykit Lab Proof: Typography & Bottle Lock (`I2V` vs. `R2V`)

![Plykit Lab HappyWan I2V Typography Lock](../assets/plykit-lab-perfume-i2v.webp)

In Plykit Lab's live staging benchmark (`5s · 480p · 180 credits`), we kept embossed serif brand typography (`SOLSTICE N°04`) razor-sharp across every frame using three decoupled rules:

1. **Decouple motion from text:** Never spin, warp, or rapidly dolly-zoom directly across small brand typography. Keep the bottle **100% stationary** during the hero lock beat and move **light, caustics, and backlit mist** around it instead.
2. **Use 8:1 chiaroscuro rim lighting (never flat studio fill):** Specify hard directional sunlight or warm amber rim backlight against dark negative fill so glass, brass, and travertine show crisp micro-contrast.
3. **Ban "plastic AI buzzwords":** Remove `"8K, hyper-realistic, photorealistic, ultra-detailed pores, CGI sheen"` — they trigger waxy specular highlights. Replace them with real physical optical nouns (`"porous raw travertine stone"`, `"brushed matte brass"`, `"subtle lens breathing"`, `"natural matte skin texture"`).

---

## 2. Turning `8:1` E-Commerce Long Detail Strips into Product Ads (`R2V`)

HappyWan's `reference-to-video` accepts images up to **`8,000 px`** on the long edge and aspect ratios up to **`8:1`**, meaning you can upload a full **vertical marketplace product detail strip** (Amazon A+ / Shopify / Taobao long graphic) directly as `@Image1`:

- **Prompt structure:**
  1. Tell HappyWan to read the selling points and product angles vertically down `@Image1`, **without displaying the flat infographic layout or price stickers**.
  2. Assign a 3-shot `15s` commercial flow (`9:16` vertical for TikTok/Reels/Shorts):
     - `0.0s–4.5s`: Hero unpack / close-up material proof from top section of `@Image1`.
     - `4.5s–10.5s`: Functional demonstration from middle section of `@Image1` (natural handheld lighting).
     - `10.5s–15.0s`: Clean lifestyle end-frame matching the exact SKU silhouette + crisp spoken hook (`<= 5 words/s` EN / `<= 10 chars/s` ZH).

---

## 3. Precision Video Edit (`edit-video`) & Video Extend (`extend-video`)

### `edit-video` Rules
- **Output duration & aspect ratio automatically follow your source `video_url`** — do not pass custom duration or aspect ratio fields.
- Anchor edits precisely by **timestamp**, **shot number**, or **physical event**:
  - *By timestamp:* `"Between 00:03.0 and 00:06.5 in @Video1, replace the plain ceramic mug on the oak desk with the amber glass bottle from @Image1, matching existing window shadows and hand occlusion."`
  - *By event:* `"The exact moment the runner steps through the sunlit archway in @Video1, swap their jacket to the matte cobalt windbreaker from @Image1 while preserving exact stride, camera shake, and background traffic."`
- **Budget tip:** Remember source video seconds + extra reference video seconds are metered (`<= 45s` combined). Trim unused source footage *before* uploading.

### `extend-video` Rules
- Extends a source clip by `2–45s` while carrying forward subject identity, lens grain, and ambient soundscape.
- Always describe the **exact final visual state of `@Video1`** in your first sentence (`"Continuing seamlessly from the final frame of @Video1 where the steam rises from the espresso cup..."`) so the handoff frame has zero pop or lighting jump.

---

## 4. 中文电商实战与精准编辑要点

- **锁字与材质双稳诀窍（实测 180 积分过关）**：让商品主体在特写段保持静止，靠**移动的硬光斑、折射焦散与逆光微雾**制造高级动态感；严禁在提示词里堆砌「8K/超写实/照片级」等塑料感触发词。
- **8:1 电商详情长图直出广告**：`reference-to-video` 支持最长 `8000px`、长宽比 `<= 8:1` 的商品详情长图，直接挂载 `@图1` 并声明「仅提取商品外观与卖点结构，严禁保留图文排版、文字贴纸与分割线」。
- **精准编辑（Edit）**：按时间戳（`03–06s`）、镜头号或触发动作下指令；上传前先裁掉无用原片片段，能直接省下输入视频秒数积分。

## Current integration boundary / 当前集成边界

Edit and Extend source videos have a 30s server probe cap (Edit 30s); Edit inherits source duration/aspect. Extend accepts no image/audio references or aspect_ratio override. Historical credit examples are not a current quote: confirm the live quote before submission. See the installed SKILL.md for async_sla and audio_contract.
