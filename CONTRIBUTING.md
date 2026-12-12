# Contributing / 贡献

Submit an original prompt or link its creator and source. Include EN/ZH titles, mode and required inputs, roles/tasks/output, tags_l3, and all seven attribution fields (source_type, creator_handle, source_url, via_collection, license_spdx, sample_origin, takedown_contact). A missing license must remain NOASSERTION; never infer MIT from a public post.

Preview evidence and runnable evidence are separate. Keep Blueprint until output evidence exists; a poster alone is not an output test. Add a run CTA only when visual_ready and runnable are both true. For video provide audio intent, duration, and likeness/voice/BGM clearance. Do not upload someone else's media without appropriate permission.

Edit data/prompts.json for catalog records, then run:

```sh
python3 -m pip install jsonschema==4.10.3
python3 scripts/build_readme.py
python3 scripts/build_readme.py --check
```

The real CI is scripts/verify-workflow.yml. It checks schema, generated drift, route/wording hygiene, skill naming and byte limits. Skill instructions originate in plykitai/plykit-skills; use its synchronization script for model repositories. Keep assets unchanged unless separately authorized.

投稿前补齐来源、七字段署名、预览与可运行证据；未知协议不可写 MIT。署名修正与下架见 ATTRIBUTION.md / TAKEDOWN.md，联系 support@plykit.ai。
