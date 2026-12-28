# Narrative Beat Templates & Visual Prompt Recipes (`zack-3d-narrative`)

Use these templates to structure scripts and maintain visual consistency across every shot.

---

## Structure A: 5-Act Cinematic Narrative Short (16:9, 90 s – 6 min)

Best for eerie fables, heartfelt twists, and character-driven stories (inspired by the pacing of *"It Grants One Wish, But There's A Catch"*).

| Act | Share of Runtime | Story Job | Camera & Lighting Direction |
|---|---|---|---|
| **1. Hook & Focal Object** | 12% | Introduce the mysterious object, rule, or strange premise immediately. | Tight close-up on prop & hands; warm prop glow against cool dark backdrop. |
| **2. Human Stakes** | 23% | Establish who the protagonist loves or needs, and why they are desperate enough to take the risk. | Warm indoor key light, intimate two-shots, expressive facial close-ups. |
| **3. The Choice & Immediate Payoff** | 20% | They use the object / break the rule; it seems to work miraculously. | Warm light expands across the room; brief relief and gentle musical lift. |
| **4. The Catch Surfaces** | 25% | Small cracks appear in the miracle; the hidden cost becomes undeniable. | Shadows deepen toward cool teal/plum; tighter close-ups; score thins to ticking/drone. |
| **5. Twist & Lingering Afterimage** | 20% | A clever or bittersweet final choice reframes the catch; leave the viewer thinking after the cut. | Slow pull-back from warm interior into cold outside world, or lingering final close-up. |

---

## Structure B: 10-Beat 3D Explainer Short (9:16, 45 – 60 s, 180–220 words)

Best for punchy "what-if" or physical-mechanism explainers (~16–20 shots, 2–4 seconds per shot, ~50% cutaways).

1. **Hook:** Promise the strange premise or payoff in one crisp sentence.
2. **First Attempt:** The obvious action a regular person takes.
3. **Skeptic / Reaction:** One short beat of doubt or warning.
4. **First Failure ("But…"):** Show the immediate unexpected consequence (use a cutaway if hidden physics cause it).
5. **First Fix ("So you…"):** The intuitive workaround.
6. **Second Failure ("But…"):** Why the workaround still breaks down.
7. **Plain Principle ("You see,…"):** One everyday analogy explaining the hidden rule.
8. **The Fix That Works ("So you…"):** Clean visual demonstration of the right method.
9. **Real-World Proof ("That's why…"):** One verifiable fact anchoring the story in reality.
10. **Callback Twist:** Pay off the opening skeptic or premise in one ironic line.

**Writing rules:**
- Use concrete, drawable nouns and verbs in every sentence.
- Spell out numbers and avoid clunky jargon.
- Aim for ~3.5–4.1 spoken words per second in fast explainer mode (`2.5–3.0` words/sec in dramatic 16:9 film mode).

---

## Locked 3D CGI Visual Prompt Sentence (Optional AI Image/Video Path)

When generating concept frames or shot stills with an external image model, paste a consistent style anchor unchanged into every shot prompt so frames stay cohesive 3D CGI instead of drifting into photographs:

### 16:9 Cinematic Narrative Anchor
```text
Stylized-realistic 3D CGI animated short film frame, clean digital PBR render (not a photograph). Semi-realistic human proportions with smooth subtle skin shading, expressive eyes with crisp catchlights, matte fabric folds, and glossy specular metal/glass props. Dramatic warm-amber practical key light contrasting with deep cool navy-indigo ambient shadows and a soft cool rim light. Shallow photographic depth of field with a softly defocused painterly backdrop, ACES filmic contrast, zero film grain. Widescreen 16:9 composition. No text, no captions, no watermarks, no logos.
```

### 9:16 3D Explainer Cutaway Anchor
```text
Clearly a 3D CGI simulation render, not a photograph: clean real-time 3D engine look with simplified smooth game-character faces, realistic adult proportions, clean untextured matte clothing, and crisp architectural or anatomical cutaway planes. Soft directional daylight with gentle ambient occlusion, clear figure-ground separation, zero film grain. Vertical 9:16 composition. No text, no letters, no numbers, no logos, no captions.
```

### Motion Prompt Rule (Image-to-Video)
Never re-describe the visual style in the motion prompt — the first frame already locks it. State **only**:
1. What the subject does physically (`"The man slowly tilts the glowing golden sphere closer to his face as his brow furrows"`).
2. What secondary elements react (`"Warm amber light shifts across his fingers; dust motes drift slowly in the dark air"`).
3. Exact camera motion (`"Camera executes a slow, steady push-in toward his eyes; no cuts, no sudden morphing, no text"`).
