# Zack 3D Narrative — Style Prompt

Made from a blank page; techniques from Low-poly Isometric Island (`lowpoly-island`) and Glass Product Render (`glass-product`) in Lemo-Opuscar.

> Stylized-realistic 3D CGI narrative cinema built on tight emotional close-ups, warm-amber versus cool-indigo lighting, glowing focal props, and shallow depth of field.
> References (grammar only): modern 3D CGI internet short films and simulation explainers (semi-realistic digital humans, dramatic single-prop illumination, tight close-ups, understated voiceover, twist-driven narrative pacing); theatrical chiaroscuro lighting (warm practical key against deep cool ambient shadows). Never copy their characters, logos, plots, typefaces, or music, and never name them in a film.

## 1. Essence, and what it is not

- **Semi-realistic 3D CGI humans and tactile props.** Natural human proportions, expressive facial musculature, smooth PBR digital skin, softly folded matte fabrics, and glossy metallic or glass hero objects.
- **Warm-vs-cool cinematic contrast.** Almost every scene pairs a cool atmospheric world (deep navy-indigo night, cool teal shadow, muted plum interior) with a focused warm light source (golden-amber emissive prop, lamp key light, hearth glow) sculpting faces and hands.
- **Intimate lens, shallow focus.** Close-ups and medium close-ups carry the story; backgrounds melt into soft, painterly defocused depth so the viewer's eye locks onto eyes, hands, and the hero object.
- **Clear, understated narration with a sharp turn.** Plain storytelling builds tension step by step until a single visual reveal or ironic twist reframes everything.

Not photorealistic live-action footage (clean CG geometry and smooth shaders, no camera sensor grain or gritty film stock), not flat-shaded low-poly (`lowpoly-island` — uses smooth normals and PBR shading), not 2D cartoon or cel animation (real 3D light falloff, specular eye catchlights, and volumetric/bloom glow), not a sterile white-studio product turntable (`glass-product` — scenes are moody, lived-in narrative spaces).

## 2. Materials & rendering

- **Characters:** Smooth-shaded 3D meshes (`flatShading: false`) with subtle roughness variation on skin (`roughness: 0.48–0.58`, slight subsurface warmth), crisp glossy cornea/eye catchlights (`roughness: 0.05`, `clearcoat: 1.0`), matte woven clothing (`roughness: 0.80–0.92`), and sculpted hair strands catching rim light.
- **Hero props:** High visual contrast against skin and fabric — brushed or specular metal (`metalness: 0.85`, `roughness: 0.20`), tinted glass, or an emissive core (`emissiveIntensity: 1.8–3.5`) that acts as a real point light casting warm illumination onto nearby fingers and faces.
- **Environments & backdrops:** Soft painterly sky domes (moonlit clouds, dim stars) or restrained interiors (muted burgundy, slate blue, warm oak) kept uncluttered so defocused backgrounds frame the character silhouette cleanly.
- **Lighting rig (rule):** Every shot uses a 3-point theatrical balance:
  1. **Warm key or practical prop light** (`2700K–3400K`, amber-gold) carving one side of the face.
  2. **Cool ambient/fill** (`7000K–9500K`, indigo or teal-blue) filling shadow planes without crushing them to pure black.
  3. **Crisp rim light** (cool pale blue-white or complementary amber) separating hair, shoulders, and hands from the dark backdrop.
- **Post-processing:** ACES Filmic tone mapping, gentle ambient occlusion (GTAO/SSAO) for finger/collar contact shadows, selective UnrealBloomPass targeting emissive props and specular glints, and shallow photographic depth of field (bokeh blur on background planes). Keep film grain at `0` or near-zero so the clean 3D CGI look stays unmistakable.

## 3. Colour logic

- **Dual-temperature polarity:** Every scene anchors on one cool shadow family and one warm focal family. Never flood the frame with competing rainbow primaries.
- **Neutral skin and clothing:** Garments stay muted (charcoal, navy, desaturated crimson, olive, warm grey) so one saturated accent (a glowing gold object, a colored headband, a warning indicator) instantly reads as the focal cue.
- **Value hierarchy:** Backgrounds stay dark-to-mid value (`10%–35%` luminance); character skin sits mid-value (`40%–65%`); only the emissive hero prop, eye catchlights, and rim edges hit peak luminance (`85%–100%`).
- **Emotional shifts move temperature:** Warmth dominates safety, wonder, or hope; cool teal/indigo overtakes dread, realization, or isolation; muted plum/burgundy signals tense domestic interiors.
- Example palette (non-prescriptive): midnight sky `#101B33`, cool moon rim `#9BB8E8`, shadow teal `#1B3A4B`, muted plum interior `#4B2B31`, warm lamp/prop amber `#F6A623`, glowing core `#FFE28A`, charcoal jacket `#262A34`.

## 4. Type & subtitles

- **16:9 Cinematic Short Film (default):** Keep the picture borderless and completely clean — **no baked-in social captions, no watermarks, no decorative frames**. Deliver dialogue/narration subtitles as a separate `.srt` track.
- **Title cards (if used):** Clean modern geometric sans-serif (licence-free OFL, e.g., `Inter`, `Plus Jakarta Sans`, or `Outfit`) in warm off-white (`#F5F2EA`), wide tracking, fading cleanly over dark negative space with no heavy stroke or neon glow.
- **Optional 9:16 Explainer mode:** When explicitly making a vertical short explainer, place compact two-line captions (`2–6` words per cue) at ~68% vertical height in crisp bold white sans-serif with a subtle dark drop shadow (never covering faces or cutaways).
- **Reading-time rule:** Hold any on-screen title or subtitle cue for at least `max(1.8 s, speech + 0.6 s)`.

## 5. Motion quality

- **On ones (`24 fps` for 16:9 cinema, `30 fps` for 9:16 explainers).** Smooth, weighty easing (`cubic-bezier(0.22, 1, 0.36, 1)` for pushes and settles; gentle ease-in-out for facial turns and hand gestures).
- **Micro-life on holds:** Even in quiet dialogue or narration beats, keep subtle breathing chest rise, blinking every `3–5 s`, tiny eye darts toward the hero prop, and floating dust motes or light shimmer around emissive objects.
- **Restrained acting:** Avoid rubbery cartoon squash-and-stretch. Emotion lands through eyebrow tension, head tilts, slow hand grips, and deliberate pauses before an action.
- **Cutaways (explainer mode):** Mechanical or cross-section reveals slice cleanly with smooth linear/eased motion while the camera holds steady or creeps slowly inward.

## 6. Camera grammar

Perspective camera (`THREE.PerspectiveCamera`, `35–50 mm` equivalent focal length for medium shots, `65–85 mm` for tight emotional close-ups to compress backgrounds and enhance shallow DOF).

| Move | What it expresses | Can serve |
|---|---|---|
| Slow push-in on face or prop | rising dread, wonder, or realization | a temptation; a secret rule; the moment before a choice |
| Tight close-up on hands holding object | physical consequence and focus | activating a device; inspecting a clue; a hidden catch |
| Over-the-shoulder two-shot | intimacy, conflict, or persuasion | a promise between characters; a warning ignored |
| Locked reaction shot | emotional weight landing cleanly | bad news; witnessing a twist; silent grief or relief |
| Cross-section cutaway glide | invisible cause made concrete | how a mechanism works; what happens beneath the surface |
| Slow pull-back wide | isolation, scale, or irony | the aftermath of a wish; revealing the true setting |

- **Framing rules:** Eyes sit near the upper-third line in close-ups; hero props held near the lens stay unobstructed in the lower/middle third so they illuminate the face from below or the side.
- **Transitions:** Clean straight cuts aligned to narration clauses or foley hits (in 16:9 cinema) and optional 2–3 frame directional whip-blurs for rapid beat jumps (in 9:16 explainers). Avoid gimmicky star wipes or page flips.

## 7. Sound palette

- **Narration voice:** Warm, calm, clear storyteller delivery — slightly understated rather than shouting. Compress gently and sit `10–14 dB` above the music bed; duck the `300 Hz–4 kHz` midrange of the underscore whenever narration speaks.
- **Score timbres:** Sparse atmospheric piano, warm low strings/cello swells, soft felt synth pads, and subtle ticking or music-box/celesta motifs for uncanny moments. Avoid bombastic trailer brass unless the story truly demands a climax peak.
- **Foley:** Grounded, intimate tactile sounds — fabric rustle, wooden floorboards, glass/metal clink, breath intakes, clock ticks, soft crystalline hum for glowing objects, and muted ambient room tone or night wind.
- **Silence as punctuation:** Cut music to bare room tone or near-silence for `0.5–1.0 s` right before a twist line or crucial visual reveal.
- **Master:** `-14 LUFS` integrated, true peak `≤ -1.0 dBTP`.

## 8. Native moves

- **Prop-lit revelation.** A character holds a small glowing or reflective object near the camera; its point light sweeps warm amber across their fingers and brow while the cool night background falls into bokeh. *Fits content like:* discovering a cursed relic; opening a secret letter by candlelight; inspecting a mysterious glowing prototype.
- **Chiaroscuro realization.** A tight close-up holds as the character turns slowly from cool shadow into directional warm key light, eyes catching a sharp specular highlight right as the narration drops the twist. *Fits content like:* realizing a loophole in a contract; uncovering a betrayal; understanding a scientific paradox.
- **Clean 3D cutaway slice.** The exterior wall, ground, or casing peels away along a crisp plane to expose the interior mechanism moving in real time under smooth studio-soft lighting. *Fits content like:* explaining how a dam fails; showing what happens inside a lock or engine; revealing hidden tunnels beneath a house.
- **Time-loop / aftermath pullback.** Camera pulls slowly backward through a doorway or window from warm interior light into cold passing night outside, sealing the irony of the ending. *Fits content like:* a wish with an unintended catch; a city changing around an unchanged room; the quiet cost of a shortcut.

## 9. Pitfalls of the medium

- **Photorealistic drift:** Prompting or texturing too harshly turns frames into uncanny stock photos instead of clean 3D CGI. Keep skin smooth, fabrics simplified, and lighting deliberately sculpted.
- **Flat, unmotivated lighting:** Uniform front light destroys the cinematic mood. Always separate warm key from cool fill/rim.
- **Dead, frozen dolls:** Completely static faces during a 4-second narration line look broken. Keep subtle blinks, breathing, and slow camera drift.
- **Crushed shadows or blown highlights:** Emissive props without ACES Filmic tone mapping clip faces to flat white; clamp bloom threshold carefully.
- **Cluttered backgrounds:** Busy high-frequency textures distract from faces; darken and softly defocus everything behind the subject.
- **Baked captions on 16:9 cinema:** Giant social captions ruin emotional close-ups; keep 16:9 clean and deliver `.srt` subtitles separately.

## 10. Engine

Reusable starter engine in `scripts/scaffold_project.py` (generates a standalone Three.js ES-module scene `scene/index.html` with PBR lighting rig, warm emissive hero-prop point light, cool rim light, ACES Filmic tone mapping, and deterministic `window.renderAt(t)` frame-stepping hook for headless Chromium / Lemo-Opuscar `core/render/` capture, plus `build.sh` for `ffmpeg` H.264 + `-14 LUFS` loudness normalization).

For projects running inside `lemo-opuscar`, combine this style's `scene/index.html` with `$LIB/core/render/frames.mjs`, `$LIB/core/tts/`, and `$LIB/core/mux.sh`.

## 11. Variation space

The agent decides the story genre, cast, setting, focal prop, palette temperature within warm-vs-cool polarity, aspect ratio (`16:9` film vs. `9:16` explainer), pacing, and score.

- **Three structures:** a 5-act uncanny fable built around a single rule-bound object; a 10-beat "what-if" engineering failure-and-fix explainer with cutaways; a two-character quiet mystery told through alternating reaction close-ups.
- **Three openings:** tight macro close-up on hands unwrapping a glowing object in darkness; cold-open narrator hook over a 3D cross-section cutaway; silent wide exterior pushing slowly through a glowing window into an intimate room.
- **Three endings:** slow pull-back leaving the character trapped in the warm glow of their own choice; crisp final cutaway proving why the twist was inevitable; sudden cut to black on a single sound effect (a clock chime, a lock clicking) half a beat after the final line.
