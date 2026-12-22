# AbamKamil Gaming — video editing repo

- **Editing style:** always follow `STYLE.md` (section 4 = hook rules; use the `hook-check` skill for every script/hook) for any new video edit (layout, premium motion
  graphics, humour elements, CTA, workflow). The user writes in casual Malay; reply in casual Malay.
- **Reference implementation:** `tips-series/` (HyperFrames 0.9.46 pipeline).
  - `build/cut.py` — cut, tighten pauses, de-glare glasses, B-roll → `assets/pN/`
  - `build/parts.py` — per-part spec (segments, hook, bubbles, tags, stickers, memes, scenes, SFX, music)
  - `build/gen.py` + `build/template.html` — generate `pN/index.html`
  - `build/storyboard.py` — preview sheet without rendering
  - Final render: `npx --yes hyperframes@0.9.46 render --resolution portrait -f 60 -q delivery --video-bitrate 10M -o final/X.mp4 pN`
- Media (source video, SFX, music, icons) is not in git; it comes from the user's Google Drive folder.
- Never render a final without showing a preview first and getting approval.
