# AbamKamil Gaming — video editing repo

- **Editing style:** always follow `STYLE.md` for any new video edit (layout, premium motion
  graphics, humour elements, CTA, workflow). The user writes in casual Malay; reply in casual Malay.
- **Reference implementation:** `tips-series/` (HyperFrames 0.9.46 pipeline).
  - `build/cut.py` — cut, tighten pauses, de-glare glasses, B-roll → `assets/pN/`
  - `build/parts.py` — per-part spec (segments, hook, bubbles, tags, stickers, memes, scenes, SFX, music)
  - `build/gen.py` + `build/template.html` — generate `pN/index.html`
  - `build/storyboard.py` — preview sheet without rendering
  - Final render: `npx --yes hyperframes@0.9.46 render --resolution portrait -f 60 -q delivery --video-bitrate 10M -o final/X.mp4 pN`
- **Pulling / gacha content reference:** `pull-pool/` (`build/edit.py` segments, `build/cut.py`, `build/gen.py` +
  `build/template.html`). Latest approved layout (seam y≈820, footage & scene cards right under the badge) — see STYLE.md §2 and §9.
  Final render: `npx --yes hyperframes@0.9.46 render --resolution portrait -f 60 -q delivery --video-bitrate 8M -o final/X.mp4 .`
- Media (source video, SFX, music, icons) is not in git; it comes from the user's Google Drive folder.
- Never render a final without showing a preview first and getting approval.
