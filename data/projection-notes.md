# Distribution projection / 分发投影边界

Migrated on 2026-12-12 from the pre-existing local prompt catalog. Preserve record IDs, full prompts, creator handles and original source URLs. This file set is not the full RecipeSpec v2 execution schema and does not claim the upstream recipe compiler has run. Integration into the product's src/lib/recipes/specs remains outside this repository task.

Roles/tasks/output use the canonical 5×8×5 vocabulary. Legacy topic labels remain only as open tags_l3. Four shelf flags are distinct; cta_mode is derived from visual_ready && runnable. index_eligible remains false until a separate publication review.

HappyWan: only the three existing Lab frame strips are counted as verified output previews. Poster-only records retain their assets but do not become visual_ready. Existing site_ready is a historical catalog signal for runnable; no fresh online availability test was run. NB3: existing Lab renders with verification_status=plykit_live_rendered count as previews. No record had a site_ready execution signal, so runnable defaults false and there are no NB3 run buttons pending online verification. Counts describe this local export only.

Third-party source licenses were not evidenced in the old catalog: license_spdx=NOASSERTION, not MIT. Public URLs and creator credit do not grant reuse rights. Preserve the source and seek clearance before commercial reuse; see TAKEDOWN.md.

Regeneration: edit data/prompts.json, run python3 scripts/build_readme.py, then python3 scripts/build_readme.py --check. JSONL, per-prompt Markdown, bilingual README, attribution and llms.txt are deterministic exports. Skill instructions are synchronized from the horizontal pack, with provenance hashes checked by scripts/verify_skills.py there.
