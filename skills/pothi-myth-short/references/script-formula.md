# 6-Beat Mythological Short Script Formula & Visual Prompts (`pothi-myth-short`)

---

## The 6-Beat Vertical Short Arc (45–60 Seconds, 130–175 Words)

Designed for high retention on YouTube Shorts and Instagram Reels (modeled on the narrative rhythm of *"प्रह्लाद जी ने भगवान पर गदा क्यों चलाई?"*).

| Beat | Time | Narrative Job | Visual Stage & FX |
|---|---|---|---|
| **1. Paradox Hook** | `0–4 s` | Open with a shocking contradiction or mystery question that stops the scroll immediately. | Centered chibi hero in crimson-gold sunburst + **Top Hook Ribbon** stamps in (`"KASAM!"`, `"SHAPATH!"`, `"1000 SAAL!"`). |
| **2. Sacred Context** | `4–12 s` | Establish who the protagonist is and the emotional bond or vow behind the story. | Warm golden center glow, subtle sparkle on crown/weapon, clean 3/4 hero pose. |
| **3. Escalation & Clash** | `12–28 s` | Introduce the conflict, challenge, or fierce confrontation. | Smash-cut to **Silhouette Slash Mode** (near-black backdrop + glowing neon-orange diagonal impact streaks + screen shake). |
| **4. Turning Point** | `28–40 s` | Brute force or pride hits a wall; a guide or inner realization shifts everything. | Brief silence (`0.5 s`), close punch-in on expressive eyes, shift from harsh dark to soft amber dawn. |
| **5. Resolution & Grace** | `40–52 s` | Humility, wisdom, or devotion achieves what force never could. | Radiant golden sunburst return; character bows or lays down weapon; gentle flute/temple bell swell. |
| **6. Moral Punchline + CTA** | `52–60 s` | Distill the entire tale into one memorable contrast line, then ask a genuine viewer comment question. | Warm centered hero tableau + gold-highlighted final punchline caption. |

---

## Caption Formatting Rules (Two-Tone Kinetic Style)

- **Chunk length:** `2–4` words per subtitle cue (never a paragraph).
- **Color pairing:** Primary words in crisp white (`#FFFFFF`); **1 emphasized keyword** per cue in glowing amber-gold (`#FFB300`).
- **Outline:** Thick dark espresso/black stroke (`#120607`, `6 px` at 1080×1920) + subtle drop shadow.
- **Safe placement:** Centered horizontally at `y = 74%–78%` (`MarginV = 420` from bottom in ASS `PlayResY: 1920`) so YouTube Shorts titles and descriptions never cover it.

### Example Bilingual / Hinglish Caption Sequence
```json
[
  { "start": 0.0, "end": 1.6, "text": "KASAM kha kar", "highlight": "kha" },
  { "start": 1.6, "end": 3.4, "text": "Prahlad ne GADA uthayi", "highlight": "GADA" },
  { "start": 3.4, "end": 5.2, "text": "1000 saal yuddh chala", "highlight": "1000 saal" }
]
```

---

## Transparent Scripture Citation Block (For Video Descriptions)

Always append accurate citations to the project's `TREATMENT.md` and description notes:

```markdown
कथा का आधार / Story Sources:
- [Incident 1]: [Scripture Name, Skandha/Parva X, Adhyaya Y]
- [Incident 2]: [Scripture Name, Parva/Kanda X, Adhyaya Y]
नोट / Note: If two Puranic accounts are woven together, state clearly that regional or textual variations exist.
```

---

## Locked 2D Character & Scene Prompt Anchors (Optional Vector/Illustration Path)

If generating character sprites or key illustrations externally before compositing onto the `scene/index.html` Canvas stage, lock the exact 2D look across every frame:

### Normal Crimson-Gold Sunburst Character Sprite
```text
Bold-outlined 2D digital cartoon vector illustration in Indian mythological storytelling style (NOT 3D CGI, NOT pixel art, NOT photorealistic). Stylized chibi character proportions (head-to-body ratio 1:2.7), large expressive eyes, thick clean dark ink outlines, smooth cel fills with subtle warm gold metallic gradients on crown, armor, jewelry, and weapon. Centered frontal heroic pose against a flat royal crimson sunburst radial backdrop with a warm golden central glow and tiny 4-point sparkles. Flat 2D graphic plane, zero lens blur. Vertical 9:16 composition. No text, no watermark, no logos.
```

### High-Impact Silhouette Slash Frame
```text
Dramatic 2D vector anime/cartoon impact frame on a near-black (#0A0709) background. Pure dark silhouette of a mythological warrior and falling crown sliced across the center by blazing neon orange-yellow diagonal energy slash beams with glowing sparks. High graphic contrast, crisp 2D glow bloom, zero photorealism, zero text, vertical 9:16 composition.
```
