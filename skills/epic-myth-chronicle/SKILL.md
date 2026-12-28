---
name: epic-myth-chronicle
description: >-
  Direct, script, and produce 9:16 vertical stylized 2D puppet-rigged mythological
  history Shorts with animated geographical map cutaways, paper-grain texture,
  3-tier stacked yellow/white hook titles, 1-2 word dynamic Hinglish/Hindi captions,
  and multi-source scholarly scripture citations (inspired by @AlmostRelevant7's
  "The Sage Who Became the Deadliest Warrior in History"). Use when the user asks
  for a serious epic Hindu mythology / historical warrior Short with map animations,
  multi-part cliffhanger storytelling, or scholarly source-verified narrations.
---

# Epic Myth Chronicle

Produce cinematic **9:16 vertical (`1080×1920`) stylized 2D vector mythological chronicles** combining puppet-rigged semi-chibi storybook characters, tactile paper-grain overlays, fiery warm-vs-cool scene palettes, top-down animated geographical map/cloud cutaways, bold 3-tier stacked opening hook typography, crisp 1–2 word alternating white/yellow captions, and rigorous multi-source scripture citations.

> **Originality & scholarly rigor rule:** Learn the visual framing, color atmosphere, map-cutaway grammar, and scholarly citation habit only. Never copy another channel's exact scripts, audio, or artwork. Always distinguish canonical scripture passages from later oral/Puranic tradition (using phrasing like *"kehte hain"* when citing popular retellings).

## Reference Files & Helpers

- **Lemo-Opuscar Style Prompt (1080×1920, all 11 invariants):** [STYLE.md](./references/STYLE.md)
- **Lemo-Opuscar metadata manifest:** [style.json](./references/style.json)
- **Project scaffolder (map/cloud Canvas 2D stage, 3-tier hook title, 1–2 word alternating white/yellow ASS captions, multi-source citation template, `build.sh`):** [scaffold_project.py](./scripts/scaffold_project.py)

## Workflow

### 1. Brief & Multi-Source Research
Confirm the mythological or historical episode, part number (if serialized), and language (Hinglish/Hindi or English). Research primary textual sources first (e.g., *Mahabharata* Parva & Section, *Srimad Bhagavatam* Skandha & Chapter) and explicitly separate:
- **Primary scriptural facts** (cited by book/chapter/section).
- **Later Puranic or folk retellings** (flagged verbally with *"kehte hain"* / *"tradition says"* and documented transparently in description notes).

### 2. Scaffold the 9:16 Chronicle Project
```bash
python3 scripts/scaffold_project.py <episode-slug> \
  --title "Your Chronicle Title" \
  --hook-lead "MAA KE 21 AANSU..." \
  --hook-gold "21 BAAR" \
  --hook-white "SANHAAR!" \
  --out ./films
```

### 3. Script Formula (Serious, Gripping 55–75 s Epic Chronicle)
Keep tone intense, respectful, and dramatic (**no slapstick comedy**):
1. **Staggered Mystery Hook (0–5 s):** Open with a shocking paradox backed by the **3-tier stacked hook title** in the upper third (`Small white lead-in` → `Huge bright yellow-gold number/keyword` → `Bold white punchline`).
2. **Escalating Questions (5–15 s):** Stack 2–3 tight rhetorical questions that frame the stakes and antagonist.
3. **Hidden Origin Reveal (15–32 s):** Drop the unexpected seed of the entire saga (*"Is poore raaz ki jad hai…"*), shifting palette to a moonlit or warm portrait scene.
4. **Epic Turning Point & Map Scale Cutaway (32–52 s):** Show the legend's lasting physical or geographic mark via a **parting-clouds top-down vector map cutaway**.
5. **Cliffhanger / Comment Question + Part Tease (52–65 s):** Close with an intriguing unanswered mystery or viewer question inviting comments and the next part.

### 4. Lock the Visual Look
Follow every invariant in [STYLE.md](./references/STYLE.md):
- **Puppet-rigged 2D vector illustration:** Semi-chibi `1:3–1:4` heroic proportions, clean cel/gradient vector fills with dotted garment textures and fine paper-grain overlay (no heavy black comic outlines, no felt stitch lines, no 3D CGI).
- **Palette by mood:** Fiery burnt-orange/amber + burgundy ground for action clashes; saffron + parchment arched halo for character portraits; deep indigo-magenta + bright white full moon for emotional night scenes; cool textured teal sea + parting white clouds + sandy-tan landmass for map cutaways.
- **Clean frame:** Soft top-and-bottom dark vignettes, **zero corner watermarks**, **zero decorative borders**, **zero persistent top banners**.
- **Captions:** Rapid **1–2 word** bold sans-serif pops in the lower third with dark outline/shadow, alternating pure white and bright yellow highlights.

### 5. Build & Verify
```bash
python3 generate_epic_ass.py script.json captions.ass
./build.sh frames audio/mix.wav out.mp4
```

Verify before delivery:
- [ ] Upper-third 3-tier hook title reads cleanly without covering faces.
- [ ] At least one parting-cloud animated map or geographic scale shot grounds the legend.
- [ ] 1–2 word alternating white/yellow captions stay above the bottom Shorts UI safe zone.
- [ ] Primary scripture citations and later-tradition notes are accurately documented in `SOURCES.md`.
- [ ] Zero watermarks; audio mastered to `-14 LUFS` with narration prominent above dramatic Indian percussive/string underscore.
