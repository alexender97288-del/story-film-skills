# Story Film Skills

Standalone **Antigravity & Claude Code agent skills** with full **Lemo-Opuscar `STYLE.md`** support, featuring three distinct storytelling video styles.

## Included Skills

| Skill | Format | Visual Style | Inspiration / Channel |
|---|---|---|---|
| [`zack-3d-narrative`](./skills/zack-3d-narrative/SKILL.md) | **16:9** (`1920×1080`) + optional 9:16 explainer | Stylized-realistic **3D CGI narrative cinema** — warm-amber vs. cool-indigo lighting, glowing focal props, tight emotional close-ups, shallow DOF, twist-driven narrative | Zack D. Films (*It Grants One Wish, But There's A Catch*) |
| [`pothi-myth-short`](./skills/pothi-myth-short/SKILL.md) | **9:16** (`1080×1920`) vertical Short | Bold-outlined **2D vector/cartoon mythological Shorts** — chibi proportions, crimson-and-gold radial sunbursts, ornate scalloped frame, dark-silhouette neon-orange slash cuts, top hook ribbon banner, two-tone white+gold captions | PothiPixel (*प्रह्लाद जी ने भगवान पर गदा क्यों चलाई?*) |
| [`vedic-mysteries-katha`](./skills/vedic-mysteries-katha/SKILL.md) | **9:16** (`1080×1920`, 60–75 s) + optional 16:9 long katha | Flat **2D paper-cutout / stitched-patchwork chibi cartoon** — dashed white stitch outlines, felt-appliqué look, ElevenLabs Neel (`eleven_v4`) narration, stitched Hinglish top banners, mid-story `GUDH RAHASYA` beats, word-by-word enlarged karaoke subtitles | **Vedic mysteries** (`@Vedicmystrieshindu`) |

> **Originality note:** Reference-inspired skills codify lighting, framing, color logic, pacing, and narrative structure only — never copying copyrighted characters, channel watermarks, logos, scripts, or audio.

---

## Repository Structure

```text
story-film-skills/
├── .claude-plugin/
│   ├── marketplace.json
│   └── plugin.json
├── skills/
│   ├── zack-3d-narrative/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── STYLE.md            # Full 11-section Lemo-Opuscar Style Prompt
│   │   │   ├── style.json          # Lemo-Opuscar metadata manifest
│   │   │   └── beat-templates.md   # 5-act short film & 10-beat explainer recipes
│   │   └── scripts/
│   │       └── scaffold_project.py # Scaffolds TREATMENT.md, shots.json, Three.js scene, build.sh
│   ├── pothi-myth-short/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── STYLE.md            # Full 11-section Lemo-Opuscar Style Prompt (1080×1920)
│   │   │   ├── style.json          # Lemo-Opuscar metadata manifest
│   │   │   └── script-formula.md   # 6-beat mythological arc, caption rules & citations
│   │   └── scripts/
│   │       └── scaffold_project.py # Scaffolds TREATMENT.md, script.json, ASS captions, Canvas 2D stage, build.sh
│   └── vedic-mysteries-katha/
│       ├── SKILL.md                # Full Vedic Mysteries (@Vedicmystrieshindu) producer skill & story bank
│       ├── references/
│       │   ├── STYLE.md            # Full 11-section Lemo-Opuscar stitched-cutout Style Prompt
│       │   └── style.json          # Lemo-Opuscar metadata manifest
│       └── scripts/
│           └── scaffold_project.py # Scaffolds stitched-cutout stage, word-by-word karaoke ASS, Neel TTS helper, build.sh
└── scripts/
    └── install.sh                  # Installs into Antigravity, Claude Code & ~/lemo-my-styles/
```

---

## Installation

### Quick Install (Antigravity + Claude Code + Lemo-Opuscar)

```bash
git clone https://github.com/alexender97288-del/story-film-skills.git
cd story-film-skills
./scripts/install.sh
```

Or install selectively:

```bash
./scripts/install.sh --antigravity   # Copies skills into ~/.gemini/config/skills/
./scripts/install.sh --claude        # Copies skills into ~/.claude/skills/
./scripts/install.sh --lemo          # Registers all three styles in ~/lemo-my-styles/
```

### Claude Code Plugin Marketplace

```text
/plugin marketplace add alexender97288-del/story-film-skills
/plugin install story-film-skills
```

### Antigravity Workspace Use

Copy the skill folders from `skills/` into `.agents/skills/` inside any project workspace, or run `./scripts/install.sh --antigravity` to install them globally.

---

## Quick Start

### 1. Scaffold a 16:9 3D CGI Narrative Film (`zack-3d-narrative`)

```bash
python3 skills/zack-3d-narrative/scripts/scaffold_project.py cursed-lantern \
  --title "The Lantern That Stops Time" \
  --mode film \
  --out ./films
```

Use `--mode short` for a 9:16 vertical 3D "what-if" explainer reel.

### 2. Scaffold a 9:16 2D Mythological Short (`pothi-myth-short`)

```bash
python3 skills/pothi-myth-short/scripts/scaffold_project.py prahlad-bhakti \
  --title "Bhakti Ki Jeet" \
  --banner "SHAPATH!" \
  --lang hi \
  --out ./films

# Generate two-tone white + gold kinetic captions (.ass)
python3 films/prahlad-bhakti/generate_ass_captions.py \
  films/prahlad-bhakti/script.json \
  films/prahlad-bhakti/captions.ass
```

### 3. Scaffold a Vedic Mysteries Hindi Katha Short (`vedic-mysteries-katha`)

```bash
python3 skills/vedic-mysteries-katha/scripts/scaffold_project.py garud-amrit \
  --title "Garud Amrit Le Gaya" \
  --hook-banner "AMRIT CHHEEN LIYA?!" \
  --source "Mahabharata, Adi Parva" \
  --mode short \
  --out ./episodes

# Generate word-by-word enlarged Hinglish karaoke subtitles (.ass)
python3 episodes/garud-amrit/generate_karaoke_ass.py \
  episodes/garud-amrit/script.json \
  episodes/garud-amrit/karaoke.ass
```

### 4. Use Inside Lemo-Opuscar

After running `./scripts/install.sh --lemo`, all three styles appear automatically in `~/lemo-my-styles/README.md` and can be invoked by name in [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar):
- `"Make a film in my Zack 3D Narrative style about ..."`
- `"Make a film in my Pothi Myth Short style about ..."`
- `"Make a film in my Vedic Mysteries Cutout style about ..."`

## License

MIT — see [LICENSE](./LICENSE).
