---
name: zack-3d-narrative
description: >-
  Direct, script, and produce stylized-realistic 3D CGI narrative short films and
  explainer reels inspired by the visual grammar of Zack D. Films ("It Grants One
  Wish, But There's A Catch"). Use when the user asks to create a 3D CGI story
  film, twist-ending short film, "what-if" 3D explainer, dramatic warm-vs-cool lit
  3D narrative video, or a Lemo-Opuscar film in the Zack 3D Narrative style.
---

# Zack 3D Narrative

Produce dramatic, stylized-realistic **3D CGI narrative short films** (16:9 widescreen default, optional 9:16 vertical explainer mode) built around tight emotional close-ups, warm-amber vs. cool-indigo/teal cinematic lighting, glowing focal props, shallow depth of field, and tight hook-to-twist storytelling.

> **Originality rule:** Learn the lighting, camera grammar, pacing, and narrative structure only. Never copy copyrighted characters, channel logos, scripts, or audio from any reference creator.

## Reference Files

Read only what you need for the current step:

- **Lemo-Opuscar Style Prompt (all 11 invariants):** [STYLE.md](./references/STYLE.md)
- **Lemo-Opuscar metadata manifest:** [style.json](./references/style.json)
- **Story structures & visual prompt blueprints:** [beat-templates.md](./references/beat-templates.md)
- **Project scaffolder:** [scaffold_project.py](./scripts/scaffold_project.py)

## Production Modes

Choose the mode that matches the user's request and available tools:

| Mode | Aspect Ratio | Length | Best For |
|---|---|---|---|
| **Cinematic Short Film** (default) | `1920×1080` (16:9) | 60 s – 6 min | Twist-ending fables, eerie/heartfelt stories, dramatic character shorts |
| **3D Explainer Reel** | `1080×1920` (9:16) | 35 – 60 s | "What-if" scenarios, physical/mechanical cutaways, rapid hook-and-twist Shorts |

## Workflow

### 1. Brief (Ask Once)
Clarify only what the user has not specified:
- **Topic & premise:** What happens, and what is the twist or emotional payoff?
- **Format:** 16:9 cinematic short film (default) or 9:16 vertical 3D explainer reel.
- **Language & voice:** Narration language (default: user's language) and whether they have a preferred voice recording or TTS engine.
- **Render path:**
  - **Code-rendered (Three.js / Lemo-Opuscar `core/`):** Zero API cost, deterministic camera & lighting, works offline.
  - **AI Image-to-Video + local ffmpeg edit:** Uses an external image/video model if the user supplies API keys, guided by the locked 3D CG style sentence in [beat-templates.md](./references/beat-templates.md).

### 2. Scaffold the Project
Run the helper script to create a clean project folder with `TREATMENT.md`, `shots.json`, a Three.js warm-vs-cool PBR starter scene, and `build.sh`:

```bash
python3 scripts/scaffold_project.py <project-slug> \
  --title "Your Film Title" \
  --mode film \
  --out ./films
```

Use `--mode short` for 9:16 vertical 3D explainers.

### 3. Treatment & Script First
Read [beat-templates.md](./references/beat-templates.md) and write `TREATMENT.md` before building shots:
- **Cinematic Short Film:** 5-act structure (Ordinary World & Hook → Inciting Prop/Rule → Escalation & Catch → Breaking Point → Twist / Emotional Resonance). Keep dialogue sparse; let the narrator carry clarity while faces and hands carry emotion.
- **3D Explainer Reel:** 10-beat formula (180–220 words, plain concrete phrasing, every sentence maps to one drawable shot, ~50% cutaway shots where mechanics matter).
- **Clean frame rule (16:9):** Keep the 16:9 narrative frame free of baked-in TikTok captions; deliver subtitles as a separate `.srt` file unless the user explicitly asks for burned-in captions.

### 4. Lock the Visual Look (Style Frame First)
Follow every invariant in [STYLE.md](./references/STYLE.md):
1. **Stylized-realistic 3D CGI:** Semi-realistic human proportions, smooth digital PBR skin/fabric/metal shaders, soft painterly atmospheric backgrounds — never photorealistic stock footage and never flat 2D vector art.
2. **Warm-vs-Cool Lighting Rig:** Pair a deep cool environment fill/rim (`#132240` navy-indigo or `#1A3B48` teal shadow) against an intense warm directional key or emissive focal prop (`#F5A623` amber-gold, `#FF7A2F` firelight).
3. **Framing & Lens:** Favor tight close-ups and medium close-ups (faces, hands, glowing hero prop) with shallow photographic depth of field (`f/2.0–f/2.8` equivalent blur on the backdrop).
4. Render one key style frame (`styleframe.jpg`) and verify contrast, readability, and 3D CG material feel before rendering all shots.

### 5. Voice, Pacing & Sound Mix
- **Voice delivery:** Calm, clear, slightly understated storyteller cadence. Trim dead pauses above `0.25 s` down to `0.14–0.22 s` in fast explainer mode; preserve deliberate `0.6–1.2 s` emotional beats in 16:9 narrative mode.
- **Audio mix:** Master to **`-14 LUFS`** integrated loudness, true peak `≤ -1.0 dBTP`. Duck underscore `-12` to `-14 dB` under narration, and punctuate prop reveals or scene transitions with subtle low whooshes, room tone, and tactile foley.

### 6. Using with Lemo-Opuscar
If the user has `lemo-opuscar` installed, register this style into `~/lemo-my-styles/zack-3d-narrative/` using the repository's `scripts/install.sh --lemo` script. Then follow `lemo-opuscar`'s `AGENTS.md` workflow with [STYLE.md](./references/STYLE.md) as the active style prompt and `core/render/`, `core/tts/`, and `core/mux.sh` for rendering and final assembly.

### 7. Validation Checklist
Before delivering the finished film, verify:
- [ ] Style frame passes warm-vs-cool contrast and clean 3D CGI readability.
- [ ] Every shot cut aligns cleanly with a narration clause or emotional reaction beat.
- [ ] No unintended text artifacts, watermarks, or third-party logos appear in rendered frames.
- [ ] Audio loudness checks out near `-14 LUFS` with crisp voice intelligibility.
