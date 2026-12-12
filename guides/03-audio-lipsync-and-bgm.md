# 03 · Native Audio, Lip-Sync Dialogue Ceilings & BGM Cloning

> **Run interactively:** [Try HappyWan Native Audio on Plykit](https://plykit.ai/happy-wan?utm_source=github&utm_medium=guide&utm_campaign=awesome-happywan-prompts)

HappyWan generates **synchronized speech, foley, ambient room tone, and music natively at `0` extra credits**. Getting broadcast-clean lip-sync and dramatic silence requires respecting strict word-rate ceilings and separating the three audio tracks cleanly.

---

## 1. Hard Dialogue Density Ceilings (Do Not Exceed)

Exceeding spoken word density forces the model to rush syllables, clip final words, or desync lip movement:

| Language | Hard Ceiling | Recommended Sweet Spot (Cinema / Drama) | Example for a 4-Second Beat |
|---|---:|---:|---|
| **English** | `<= 5 words / sec` | `2.5 – 3.5 words / sec` | `10 – 14 words` max (leaving breath + reaction pause) |
| **Chinese (Mandarin / Dialect)** | `<= 10 chars / sec` | `4 – 6 chars / sec` | `16 – 24 汉字` max |
| **Japanese / Korean** | `<= 8–10 mora / sec` | `4 – 6 mora / sec` | Short natural clauses with breath gaps |

Always leave **0.8–1.5 seconds of non-speaking pause** around major emotional turns so foley and facial micro-expressions land clearly.

---

## 2. Three-Track Audio Notation

Separate spoken dialogue, foley/SFX, and non-verbal vocalizations using consistent punctuation so HappyWan never confuses sound directions with spoken text:

- **Spoken dialogue:** `Speaker (emotion, pace, volume, vocal tone) says: "Exact line."` (in Chinese prompts, `「台词」` works reliably).
- **Foley / SFX:** `{sharp metallic latch click}`, `{accelerating coin rattle on brushed steel}`, `{boots crunching dry salt crust}`.
- **Non-verbal vocal cues:** `<soft laugh>`, `<sharp inhale>`, `<quiet sob>`.
- **On-screen typography vs. speech:** Wrap visual text explicitly with `reading exactly "SOLSTICE N°04"` and add `no subtitles, no burnt-in captions` unless you intentionally want on-screen titles.

### Inner Monologue (Voiceover Without Lip Movement)
If a character should think a line while keeping their mouth closed, state it explicitly:
> `"Character's inner monologue (voiceover only — lips remain completely closed, zero lip-sync movement, quiet room tone stays audible underneath): 'He already signed it.'"`

---

## 3. Acoustic Silence & Negative Audio Constraints

By default, video models love adding generic orchestral music or rain noise. For commercial TVCs or tense thriller scenes, **state negative audio rules explicitly**:
- `"Native acoustic foley only, strictly NO background music, NO rain, dead-quiet dry room tone (-45dB)."`
- Use **instantaneous acoustic cutoffs** for high drama (e.g., `"accelerating metallic coin rattle cuts to absolute zero on the exact frame the detective's index finger pins the coin flat against the steel"`).

---

## 4. Reference Audio & BGM Cloning (`@Audio1`)

In `reference-to-video` and `edit-video`, you can attach up to **10 reference audio files** (`<= 45s` combined, **`0` extra credits**):
- **Voice timbre clone:** `"Use @Audio1 strictly as the speaking voice timbre and cadence for the host."`
- **BGM / rhythm lock rule:** When cloning a music track's beat structure from `@Audio1`, **set your target video `duration` to match the exact duration of `@Audio1`** so the audio-visual edit stays locked to the bar grid.

---

## 5. 中文配音与三轨声景速查

- **语速死线**：中文严格 `<= 10 字/秒`（古装/情感文戏强烈建议 **`4–6 字/秒`**），英文 `<= 5 词/秒`，每段留足换气和停顿留白。
- **三轨防串味**：台词写清说话人+情绪+语气词并用 `「 」` 包裹；音效用 `{ }`；非语言气息用 `<轻笑>` / `<吸气>`；内心独白必须注明**「嘴唇紧闭不对口型」**。
- **反音乐污染**：写实片、广告微距或审讯文戏务必明写**「纯现场同期拟音，严禁配乐/背景音乐，无字幕」**。
- **复刻参考 BGM**：挂载 `@Audio1` 复刻节奏或配乐时，视频输出时长必须与该参考音频时长保持一致。

## Current integration boundary / 当前集成边界

Edit and Extend source videos have a 30s server probe cap (Edit 30s); Edit inherits source duration/aspect. Extend accepts no image/audio references or aspect_ratio override. Historical credit examples are not a current quote: confirm the live quote before submission. See the installed SKILL.md for async_sla and audio_contract.
