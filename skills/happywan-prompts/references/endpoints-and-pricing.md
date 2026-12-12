# Modes, sources and quoting / 模式与报价

Official sources: https://github.com/AlibabaCloud-Official/HappyWan and https://qwencloud.com/models/happywan
Live Plykit quote: https://plykit.ai/happy-wan

These are Plykit workflow boundaries, not an upstream endpoint URL contract.

| Mode | Inputs | Output and special limits |
|---|---|---|
| text-to-video | prompt | 2–45s |
| image-to-video | start image; optional end image | 2–45s |
| reference-to-video | <=50 images, <=10 videos, <=10 audio, <=70 total | 2–45s; videos combined <=45s, audio combined <=45s |
| edit-video | source video <=30s; <=50 images, <=9 extra videos, <=10 audio | source duration/aspect; video references combined <=45s |
| extend-video | source <=30s, <=9 extra video references | 2–45s extension; source aspect; no images/audio/aspect_ratio |

Images: 240–8,000px, input ratio <=8:1 (not an output aspect).
Resolution: 480p/720p/1080p. Prompt <=25,000 characters; 24fps.

2026-12-12 maintained rate snapshot (credits/second): Standard 36/72/144;
Prime 50/100/200; Prime input reference video 30/60/120 (60%).
Standard input video uses the output rate. Images, audio references and native audio add 0 credits.
Example: Standard 5s 480p without input video = 180 credits.
Estimate = output seconds × output rate + billable input video seconds × input rate.
Always obtain the live Plykit quote for actual execution; do not turn historic samples into price guarantees.

[Full mode table and worked examples](01-five-modes-and-specs.md).
