# Eight video failure cases / 视频八项避坑

Maintained from the 2026-12-12 HappyWan canonical guide and ecosystem handoff; these are inherited findings, not new tests.

| Symptom | Correction / 改写或路由 |
|---|---|
| 45s HD costs too much | Validate 5s 480p first, then quote the final length |
| Unwanted BGM in silence | Add "NO background music, dead-quiet dry room tone"; choose audio false for a fully silent deliverable |
| Reference-video charges or Edit rejection | Quote input video too; Edit/Extend source cap is 30s |
| Long pure T2V drifts | Add visual references or consider MAGI-2 after checking availability |
| Small packaging text drifts | Hold a locked hero frame; overlay fine text afterward |
| Dialogue drops words / edited voice feels stiff | EN <=5 wps, ZH <=10 cps; shorten lines; consider Seedance 2.5 for difficult video edits |
| Too many references conflict | Assign inclusion/exclusion per reference; <=70 total; 8:1 applies to input images |
| Slow jobs trigger duplicate submissions | Wait 2–10 min as specified in async_sla; poll >=15s; recover existing job |

Check likeness, voice and commercial BGM permission separately. Do not infer rights from a public source link.
