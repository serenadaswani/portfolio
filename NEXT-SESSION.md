# Next session: start here

## Where we are (2026-11-17)
- **Repo:** cleaned up to this portfolio version only, one folder per project (`landing/`, `procense/`, `mensio/`, shared `design-system/`). Work happens on branch `claude/intelligent-thompson-ninkq1`; `main` still has the old site and is untouched. See `CLAUDE.md` for the layout and the build commands.
- **Design system:** Paper × Midnight v1.9.1. Browse it: https://claude.ai/artifact/4Xae2JhSbDpb6tUHM1wuGL
- **Landing:** the Philz-style project carousel, then About + Experience (`landing/index.html`). Preview: https://claude.ai/artifact/C1XbodJGNzah9CmtwPC57X
- **Procense case study:** being revised section by section (`procense/index.html`). Latest: Serena's revised Figma screens (landscape tablet) with annotation cards, a web → tablet before/after slider in Tablet-first, and a Portrait section. Preview: https://claude.ai/artifact/2gZUFA1RvTXkHAzd5tXFCj
- **Mensio case study:** paused (`mensio/index.html`). Preview: https://claude.ai/artifact/4QCoQ9xmyxaqjczJaoChaz

## Agenda
1. **Procense, keep iterating.** Review the new solution screens, annotation copy and badge placement, the slider and the Portrait section. Still to confirm with Serena: the interview insights (written at her request, not from real notes) and the Fig. 1 estimates (labelled "for illustration"). The hero is still an empty well.
2. **Mensio (in progress, 2026-11-30).** Section-by-section revision with Serena; see the Mensio notes in `CLAUDE.md`. Next session starts here:
   - Swap in Serena's new-design exports (she'll put them in `mensio/Figma/`): new screens for the slider's After image, the five bento crops, Fig. 11's Choose a path / Metrics / Date range / Review / Your chart, and the full prototype video (for the hero well). Convert PNGs to 1440-wide WebP in the browser pane (canvas `toBlob('image/webp', .86)` + a one-off local receiver), re-crop the bento (`BENTO` image width % and translate in `mensio_parts.py`), and re-check the TL;DR solution badge positions (`MS_SHOTS` in `casestudy.py`) on the new flowtype / metrics / review screens.
   - Still open: Serena's 3–5 old-builder issues (callouts are drafts), the analyst session video for What we found, the draft What I learned lessons, the customer-group shares question, and the Design × engineering content (QA board is illustrative).
3. **OmniSynkAI (started 2026-11-19).** First pass at `omnisynkai/index.html`, built by `casestudy_omnisynkai.py` from the Framer copy; screens are stills from the approved prototype video (PM's permission, team credited), in `omnisynkai/figma/` (PNG) and `assets/screens/` (JPEG; no WebP encoder here). Landing card links to it. Next: revise section by section with Serena; confirm the 50% figure's source, whether it shipped, and the team size. Serena is rebuilding the screens in Figma with Claude in Chrome (`omnisynkai/figma-rebuild-prompt.md`).
4. **Apple (under NDA).** See the pointer in CLAUDE.md; the agenda for it is in `.private/apple-notes.md`.
5. **Ship path.** Live on GitHub Pages from `main` (https://serenadaswani.github.io/portfolio/) since 2026-11-17; Claude can push from the shell (see CLAUDE.md). Still: the Résumé link is a placeholder, and the paused Mensio draft is public.

## Getting Figma screens in
The Figma MCP is on the Starter plan and runs out of calls quickly. Export frames as PNG (2x) in Figma, then commit them on GitHub (signed in as serenadaswani) into the project's `figma/` folder, and convert to `.webp` in `assets/`.
