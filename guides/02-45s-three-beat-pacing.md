# 02 · Mastering 45-Second Single-Pass Cinema & Pacing

> **Run interactively:** [Browse HappyWan Prompts on Plykit](https://plykit.ai/happy-wan/prompts?utm_source=github&utm_medium=guide&utm_campaign=awesome-happywan-prompts)

HappyWan's headline differentiator is **single-pass generation up to 45 seconds** (`24 fps`). However, throwing a 2-sentence prompt at a 45-second slider produces floating slow-motion drift and muddy pacing. High-performing 30–45s sequences share five structural rules.

---

## 1. The `1 + 3 + 1` Five-Beat Architecture

Divide long takes (20–45s) into explicit `0.1s`-precision timestamped beats so the model knows *when* to cut, accelerate, or land:

```text
[00:00.0–00:03.5] HOOK (Beat 1): Immediate visual or acoustic trigger (macro prop, sudden motion, sharp sound). Never start with a static wide shot.
[00:03.5–00:15.0] ESCALATION A (Beat 2): Establish spatial geography & conflict via motivated camera movement.
[00:15.0–00:28.0] TURN / REVERSAL (Beat 3): Shot-scale contrast (over-the-shoulder -> extreme close-up -> detail cutaway).
[00:28.0–00:39.0] CLIMAX (Beat 4): Peak physical action, emotional reveal, or speed-ramp impact.
[00:39.0–00:45.0] LANDING (Beat 5): Deliberate settle onto hero frame or punchline with 1–2 seconds of acoustic breathing room.
```

---

## 2. Lock the 180° Axis with Fixed Physical Landmarks

**Why shots flip left-to-right:** Saying `"Character A stands on the left, Character B on the right"` breaks as soon as the camera orbits or cuts to an over-the-shoulder (OTS) reverse shot.

**The fix:** Anchor characters to **immovable physical landmarks** in the room before describing camera angles:
- *Weak:* `"Woman on the left argues with the man on the right."`
- *Strong:* `"Carved oak window frames the east wall; brass tea table sits center; glowing hearth sits behind the south corner. Woman sits facing the window; man sits with his back to the window. Maintain strict 180-degree camera axis across all OTS reverse cuts."`

---

## 3. Kill the "AI Slow-Motion Float" Trap

In Plykit Lab's commercial benchmarks, combining `"1000fps"` + `"slow push-in"` + `"soft studio light"` caused lethargic, lifeless clips. Instead, engineer **kinetic contrast**:

1. **Declare real-time `24fps` motion speed** for dialogue and human movement; reserve high-speed slow-motion exclusively for a timed **speed-ramp window** (e.g., `2.5s–5.5s`).
2. **Cut mid-action, never after a walk finishes:** Start shots mid-gesture (`"her hand yanks the crimson key briskly out of the black foam cutout"`) instead of showing 4 seconds of walking into frame.
3. **Add foreground parallax references:** For FPV or chase shots, place physical objects whipping past the lens (`"jagged ice spires whip past bare inches from the lens every second"`) so velocity feels visceral.

---

## 4. Prevent Multi-Grid Bleed & Reference Freeze

When feeding a character turnaround sheet (`2×2` or `3×3` grid) or white-background product sheet into `reference-to-video`:
- Explicitly declare an **inclusion + exclusion rule** in the first two lines:
  > `"Use @Image1 strictly for the woman's face, hair, and cream coveralls — do NOT preserve the four-panel collage borders, white grid dividers, or flat grey studio backdrop, and do NOT freeze on the reference pose."`

---

## 5. 中文实战要点（45 秒长镜头防漂移与防跳轴）

- **前 3 秒必给钩子**：不要用静止空镜开场；前 `00:00.0–00:03.5` 用微距道具、突发动作或强瞬态音效直接抓人。
- **用固定物理参照物锁死 180° 轴线**：别写「甲在左、乙在右」，改成「雕花木窗在东侧、长桌居中，甲背窗而坐、乙面窗而坐」，正反打（OTS）绝不跳轴。
- **破除「AI 慢动作漂浮感」**：明确要求 `24fps` 正常实拍速度 + 动作中段硬切（Hard cut on action）+ 局部变速（Speed-ramp），严禁通篇 `slow push-in`。
- **多宫格定妆照排雷**：首行必写「仅提取人物外貌与服饰，严禁保留四宫格分割线、灰底棚拍背景或静止摆拍姿势」。

## Current integration boundary / 当前集成边界

Edit and Extend source videos have a 30s server probe cap (Edit 30s); Edit inherits source duration/aspect. Extend accepts no image/audio references or aspect_ratio override. Historical credit examples are not a current quote: confirm the live quote before submission. See the installed SKILL.md for async_sla and audio_contract.
