# Story Film Skills

Standalone **Antigravity & Claude Code agent skills** with full **Lemo-Opuscar `STYLE.md`** support, featuring two distinct storytelling video styles derived from modern YouTube narrative and mythological Shorts formats.

## Included Skills

| Skill | Format | Visual Style | Inspiration (Grammar Only) |
|---|---|---|---|
| [`zack-3d-narrative`](./skills/zack-3d-narrative/SKILL.md) | **16:9** (`1920×1080`) + optional 9:16 explainer | Stylized-realistic **3D CGI narrative cinema** — warm-amber vs. cool-indigo lighting, glowing focal props, tight emotional close-ups, shallow DOF, twist-driven narrative | Zack D. Films (*It Grants One Wish, But There's A Catch*) |
| [`pothi-myth-short`](./skills/pothi-myth-short/SKILL.md) | **9:16** (`1080×1920`) vertical Short | Bold-outlined **2D vector/cartoon mythological Shorts** — chibi proportions, crimson-and-gold radial sunbursts, ornate scalloped frame, dark-silhouette neon-orange slash cuts, top hook ribbon banner, two-tone white+gold captions, scripture-cited narration | PothiPixel (*प्रह्लाद जी ने भगवान पर गदा क्यों चलाई?*) |

> **Originality note:** Each skill codifies lighting, framing, color logic, pacing, and narrative structure only — never copying copyrighted characters, channel watermarks, logos, scripts, or audio.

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
│   └── pothi-myth-short/
│       ├── SKILL.md
│       ├── references/
│       │   ├── STYLE.md            # Full 11-section Lemo-Opuscar Style Prompt (1080×1920)
│       │   ├── style.json          # Lemo-Opuscar metadata manifest
│       │   └── script-formula.md   # 6-beat mythological arc, caption rules & citations
│       └── scripts/
│           └── scaffold_project.py # Scaffolds TREATMENT.md, script.json, ASS captions, Canvas 2D stage, build.sh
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
./scripts/install.sh --lemo          # Registers both styles in ~/lemo-my-styles/
```

### Claude Code Plugin Marketplace

```text
/plugin marketplace add alexender97288-del/story-film-skills
/plugin install story-film-skills
```

### Antigravity Workspace Use

Copy `skills/zack-3d-narrative` and `skills/pothi-myth-short` into `.agents/skills/` inside any project workspace, or run `./scripts/install.sh --antigravity` to install them globally.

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

### 3. Use Inside Lemo-Opuscar

After running `./scripts/install.sh --lemo`, both styles appear automatically in `~/lemo-my-styles/README.md` and can be invoked by name in [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar):
- `"Make a film in my Zack 3D Narrative style about ..."`
- `"Make a film in my Pothi Myth Short style about ..."`

## License

MIT — see [LICENSE](./LICENSE).
