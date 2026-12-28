---
name: pothi-myth-short
description: >-
  Direct, script, and produce 9:16 vertical 2D bold-outlined Indian mythological
  and folklore storytelling Shorts inspired by the visual grammar of PothiPixel
  ("प्रह्लाद जी ने भगवान पर गदा क्यों चलाई?"). Use when the user asks to create
  a Hindi, Hinglish, or English mythological YouTube Short / Instagram Reel,
  2D bold-ink cartoon folklore story, Puranic / epic storytelling vertical video,
  or a Lemo-Opuscar film in the Pothi Myth Short style.
---

# Pothi Myth Short

Produce punchy **9:16 vertical (`1080×1920`) 2D bold-outlined mythological and folklore Shorts** built around chibi-proportioned vector characters, crimson-and-gold radial sunburst staging, ornate scalloped borders, dramatic dark-silhouette neon-orange impact slash beats, top hook ribbon banners, two-tone highlighted captions, and scripture-grounded storytelling.

> **Originality & respect rule:** Learn the visual framing, color staging, beat rhythm, and source-citation habit only. Never copy another channel's watermark, character sheets, exact voiceover scripts, or audio. When telling mythological or sacred stories, verify scriptural references accurately and state when regional or Puranic traditions differ.

## Reference Files

Read only what you need for the current step:

- **Lemo-Opuscar Style Prompt (all 11 invariants, 1080×1920):** [STYLE.md](./references/STYLE.md)
- **Lemo-Opuscar metadata manifest:** [style.json](./references/style.json)
- **6-Beat mythological script formula & caption guide:** [script-formula.md](./references/script-formula.md)
- **9:16 project & kinetic-caption scaffolder:** [scaffold_project.py](./scripts/scaffold_project.py)

## Workflow

### 1. Brief (Ask Once)
Clarify only what the user has not already provided:
- **Story / episode topic:** Which mythological, historical, or folklore incident?
- **Language & caption style:** Hindi (Devanagari), Hinglish (Romanized Hindi), or English — and whether captions should match spoken language or use Hinglish emphasis.
- **Channel handle (optional):** Only include a top-left badge if the user explicitly wants their own channel handle; never copy any third-party watermark.
- **Voice & rendering:** Preferred TTS / recorded voice, and whether characters will be drawn procedurally (HTML5 Canvas / SVG via `scaffold_project.py` + Lemo-Opuscar) or supplied as 2D vector/illustration PNG sprites.

### 2. Scaffold the 9:16 Project
Run the helper script to generate a ready-to-build vertical Short workspace with `TREATMENT.md`, `script.json`, a working `.ass` two-tone kinetic caption generator, an HTML5 Canvas 2D stage (`scene/index.html`) implementing the scalloped gold/maroon frame, radial sunburst, hook ribbon banner, and neon-orange silhouette slash mode, plus `build.sh`:

```bash
python3 scripts/scaffold_project.py <project-slug> \
  --title "Your Story Title" \
  --banner "SHAPATH!" \
  --lang hi \
  --out ./films
```

### 3. Research & Script (6-Beat 45–60 s Formula)
Read [script-formula.md](./references/script-formula.md) and write the script in `TREATMENT.md` and `script.json`:
1. **Paradox / Shock Hook (0–4 s):** Open with an impossible question or contradiction (`"जिस भक्त को बचाने भगवान आए, उसी ने उन पर गदा क्यों चलाई?"`) paired with a 1–2 word top ribbon banner.
2. **Context Setup (4–12 s):** Establish the character, vow, or quest cleanly.
3. **Escalation & Clash (12–28 s):** Build tension into a confrontation; trigger a **Silhouette Slash Beat** (near-black backdrop + glowing neon-orange diagonal impact beams).
4. **Turning Point / Insight (28–40 s):** The moment brute force fails and truth/devotion is revealed.
5. **Grace & Resolution (40–52 s):** Warm gold sunburst return; emotional humility wins what battle could not.
6. **Moral Punchline + Comment CTA (52–60 s):** One memorable takeaway line + a direct viewer comment prompt.

Always record the **scriptural / literary sources** (e.g., *Shrimad Bhagavatam*, *Vaman Purana*, *Mahabharata* Parva/Adhyaya) in `TREATMENT.md` and the upload description template, noting any textual variants transparently.

### 4. Lock the Visual Look (Style Frame First)
Follow every invariant in [STYLE.md](./references/STYLE.md):
- **Aspect ratio:** Vertical `1080×1920` (9:16).
- **Ornate Frame:** Gold-and-maroon dotted/scalloped border running cleanly around the entire 9:16 edge.
- **Characters:** Bold dark ink outlines (`3–5 px` at 1080p), smooth cel/gradient fills, expressive chibi proportions (`~1:2.5–1:3` head-to-body ratio), clear iconography (*tilak*, crown, armor, weapon, robes).
- **Lighting & Staging:** Flat 2D graphic plane (zero photographic lens blur). Use a bright radial gold-amber core behind the character inside crimson sunburst rays, and switch to near-black silhouette + glowing orange-yellow slash beams for high-impact action beats.
- **Typography:** Top dark-red notched ribbon banner for beat titles; bold bottom-center captions (`2–4` words per cue) in white with warm orange-gold highlight on the key word and heavy dark outline/shadow.

### 5. Generate Kinetic Captions & Assemble
Run the generated caption builder inside the project folder to emit `captions.ass`, then assemble frames + audio + burned captions via `build.sh`:

```bash
python3 generate_ass_captions.py script.json captions.ass
./build.sh frames audio/mix.wav out.mp4
```

### 6. Using with Lemo-Opuscar
Run the repository's `scripts/install.sh --lemo` to install `pothi-myth-short` into `~/lemo-my-styles/pothi-myth-short/`. Then direct films in Lemo-Opuscar using [STYLE.md](./references/STYLE.md) at its native `1080×1920` vertical resolution.

### 7. Validation Checklist
Before delivering the finished Short, verify:
- [ ] All characters, banners, and captions stay inside the `1080×1920` safe zone and clear of YouTube Shorts UI chrome (right-side buttons & lower caption bar).
- [ ] Ornate scalloped border stays consistent across normal scenes and drops cleanly during full-bleed impact cuts if desired.
- [ ] At least one high-contrast silhouette/glow impact beat breaks the crimson-gold rhythm for visual punch.
- [ ] Two-tone captions sync tightly to spoken words and hold cleanly without wrapping past two lines.
- [ ] Scripture/source citations are listed accurately in the description notes.
- [ ] Audio loudness masters to `-14 LUFS` with crisp narration above devotional/percussive underscore.
