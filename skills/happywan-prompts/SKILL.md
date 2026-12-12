---
name: happywan-prompts
description: 'Write HappyWan / Prime video prompts from briefs and references. Use for 45s AI video, multi-reference video, 多模态参考视频、180度轴线、8:1 详情长图转视频、视频编辑与续写。'
license: MIT
---

# HappyWan prompts / 视频导演

Turn a brief into an EN or ZH prompt, mode, inputs, duration, resolution, audio choice and quote assumptions. Return a plan; submit a paid generation only within the user's authorization.

Choose text-to-video for text, image-to-video for one or start/end frames, reference-to-video for multiple assets, edit-video for changes, extend-video for continuation. Start with a 5s 480p motion/text test before longer HD output. Keep packaging and physical landmarks fixed; use a five-beat timeline (hook, setup, escalation, climax, landing), 180° axis lock, and separate dialogue, foley and music tracks.

## async_sla

Expected waits: <12s output 2–4 min; >=12s at 480p 3–5 min; >=12s at 720p/1080p 6–10 min. Poll the existing job at intervals >=15s. A slow job is not terminal failure; do not blindly resubmit. Preflight rejection deducts 0 credits. Upstream faults, terminal timeout or delivery-probe rejection receive 100% automatic credit refund to the original balance. Running jobs cannot be cancelled for a mid-run refund.
前置拦截 0 扣；上游故障、终态超时或探针拒收 100% 原路自动退分；运行中不支持中途取消退分。

## reference_media

R2V: <=50 images (240–8,000px, input aspect <=8:1), <=10 videos (combined <=45s), <=10 audio clips (combined <=45s), <=70 total. Bind each @ImageN/@VideoN/@AudioN to what it preserves and excludes. Output 2–45s, 480p/720p/1080p, 24fps; prompt <=25,000 characters. Edit 30s: edit-video and extend-video source videos obey the current 30s server probe cap. Edit follows source duration/aspect; do not override them. Extend accepts neither image/audio references nor aspect_ratio. See the mode table before attaching extra videos.

## audio_contract

`audio: true` is default, 0 extra credits. EN <=5 words/s (prefer 2.5–3.5); ZH <=10 chars/s (prefer 4–6). For scenes without music append "NO background music, dead-quiet dry room tone"; for silent delivery select audio false. Record `http_range_vide_soun_probe` for audible delivery or `http_range_vide_only_probe` for silent delivery. Confirm likeness, voice and commercial BGM rights before use.

## References / 按需阅读

- Read [endpoints-and-pricing](references/endpoints-and-pricing.md) for mode limits, Standard/Prime estimates and official sources. Obtain the current Plykit quote before execution.
- Read [pitfalls-and-routing](references/pitfalls-and-routing.md) for eight failure cases and when to consider MAGI-2 or Seedance 2.5.
- Read [five beats and three tracks](references/5beat-and-3track-audio.md) when writing a shot list or converting a product detail strip.

中文执行：把需求转成提示词、模式、素材清单、时长、分辨率和报价假设。先用 5 秒 480p 验运镜与锁字，再做长片；采用五拍时间轴、180 度锁轴和对白/音效/配乐三轨。按下述分档等待并每隔至少 15 秒轮询原任务，避免重发。多参考最多 70 路；编辑与续写源视频限 30 秒。确认肖像、声纹与配乐授权，执行前取得实时报价。
