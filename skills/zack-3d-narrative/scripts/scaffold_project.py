#!/usr/bin/env python3
"""Scaffold a new Zack 3D Narrative film or explainer project.

Creates:
  - TREATMENT.md         (narrative treatment & pacing checklist)
  - shots.json           (shot-by-shot camera, lighting, and timing blueprint)
  - scene/index.html     (Three.js 3D PBR scene with warm-vs-cool lighting & bloom)
  - build.sh             (ffmpeg assembly + -14 LUFS loudness normalization)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from textwrap import dedent


def build_treatment(title: str, slug: str, mode: str) -> str:
    aspect = "1920x1080 (16:9)" if mode == "film" else "1080x1920 (9:16)"
    structure = (
        "5-Act Cinematic Narrative (Hook & Prop -> Human Stakes -> Payoff -> Catch -> Twist)"
        if mode == "film"
        else "10-Beat 3D Explainer (Hook -> Attempt -> Skeptic -> Failures -> Principle -> Twist)"
    )
    return dedent(
        f"""\
        # Treatment: {title}

        - **Slug:** `{slug}`
        - **Style:** `zack-3d-narrative`
        - **Mode:** `{mode}` ({aspect})
        - **Structure:** {structure}

        ## 1. Premise & Twist
        - **Hook (0-5 s):** _State the mysterious rule, object, or "what-if" premise._
        - **Emotional / Logical Core:** _Why does the protagonist act?_
        - **The Catch / Twist:** _What reframes everything at the end?_

        ## 2. Visual Polarity (Warm vs. Cool)
        - **Cool Shadow World:** Deep midnight indigo `#101B33` / teal shadow `#1B3A4B`
        - **Warm Focal Light:** Emissive amber-gold hero prop `#F6A623` / warm key `#FFD27D`
        - **Hero Prop:** _Describe the single physical object that drives the plot._

        ## 3. Characters
        - **Protagonist:** _Age, silhouette, muted wardrobe color, single accent detail._
        - **Counterpart / Skeptic:** _Role and emotional contrast._

        ## 4. Audio & Mix Plan
        - **Narration:** Calm, understated storyteller cadence (compressed, +12 dB over bed).
        - **Underscore:** Sparse piano + low cello drone, silent for 0.8 s before the twist.
        - **Loudness Target:** `-14 LUFS` integrated, true peak `<= -1.0 dBTP`.
        """
    )


def build_shots(title: str, mode: str) -> dict:
    width, height = (1920, 1080) if mode == "film" else (1080, 1920)
    fps = 24 if mode == "film" else 30
    shots = [
        {
            "id": "shot-01",
            "beat": "hook",
            "start_sec": 0.0,
            "duration_sec": 4.0,
            "camera": "tight_closeup_push_in",
            "lighting": "warm_prop_key_vs_cool_indigo_rim",
            "narration": "Hook line introducing the focal object or premise.",
            "action": "Hero prop glows warm amber in the foreground while camera creeps inward.",
            "foley": ["subtle_crystalline_hum", "soft_cloth_rustle"],
        },
        {
            "id": "shot-02",
            "beat": "stakes",
            "start_sec": 4.0,
            "duration_sec": 4.5,
            "camera": "medium_closeup_two_shot",
            "lighting": "warm_lamp_right_cool_teal_left",
            "narration": "Establish the protagonist's motive in plain, drawable words.",
            "action": "Character reacts with quiet determination; subtle blink and breath.",
            "foley": ["quiet_room_tone"],
        },
        {
            "id": "shot-03",
            "beat": "catch",
            "start_sec": 8.5,
            "duration_sec": 4.0,
            "camera": "chiaroscuro_face_closeup",
            "lighting": "muted_plum_backdrop_hard_warm_left_key",
            "narration": "Reveal the hidden catch as the room feels suddenly colder.",
            "action": "Slow head turn from shadow into directional key light; eye catchlight holds.",
            "foley": ["clock_tick_slow", "low_sub_swell"],
        },
        {
            "id": "shot-04",
            "beat": "twist",
            "start_sec": 12.5,
            "duration_sec": 5.0,
            "camera": "slow_pullback_wide",
            "lighting": "warm_interior_receding_into_cold_night",
            "narration": "Final twist line landing after a 0.6 second breath of silence.",
            "action": "Camera drifts backward as warm glow isolates the subject in darkness.",
            "foley": ["music_cut_to_silence", "soft_chime_tail"],
        },
    ]
    return {
        "title": title,
        "style": "zack-3d-narrative",
        "mode": mode,
        "width": width,
        "height": height,
        "fps": fps,
        "shots": shots,
    }


def build_three_scene(title: str, mode: str) -> str:
    width, height = (1920, 1080) if mode == "film" else (1080, 1920)
    return dedent(
        f"""\
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <title>{title} — Zack 3D Narrative Scene</title>
          <style>
            html, body {{
              margin: 0;
              width: 100%;
              height: 100%;
              overflow: hidden;
              background: #0b1324;
            }}
            canvas {{
              display: block;
              width: 100vw;
              height: 100vh;
              object-fit: contain;
            }}
          </style>
        </head>
        <body>
          <script type="importmap">
          {{
            "imports": {{
              "three": "https://unpkg.com/three@0.170.0/build/three.module.js",
              "three/addons/": "https://unpkg.com/three@0.170.0/examples/jsm/"
            }}
          }}
          </script>
          <script type="module">
            import * as THREE from 'three';
            import {{ EffectComposer }} from 'three/addons/postprocessing/EffectComposer.js';
            import {{ RenderPass }} from 'three/addons/postprocessing/RenderPass.js';
            import {{ UnrealBloomPass }} from 'three/addons/postprocessing/UnrealBloomPass.js';

            const W = {width}, H = {height};
            const renderer = new THREE.WebGLRenderer({{ antialias: true, preserveDrawingBuffer: true }});
            renderer.setSize(W, H, false);
            renderer.toneMapping = THREE.ACESFilmicToneMapping;
            renderer.toneMappingExposure = 1.08;
            renderer.shadowMap.enabled = true;
            document.body.appendChild(renderer.domElement);

            const scene = new THREE.Scene();
            scene.background = new THREE.Color(0x0f1a30);
            scene.fog = new THREE.FogExp2(0x101c34, 0.085);

            const camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 100);
            camera.position.set(0.0, 1.35, 3.8);

            // 1. Cool nocturnal fill & rim (signature warm-vs-cool polarity)
            const hemi = new THREE.HemisphereLight(0x6d93d6, 0x162238, 0.75);
            scene.add(hemi);

            const coolRim = new THREE.DirectionalLight(0x9bc0ff, 2.2);
            coolRim.position.set(-2.6, 2.8, -2.5);
            scene.add(coolRim);

            // 2. Stylized-realistic character bust placeholder (replace with rigged GLTF)
            const actor = new THREE.Group();
            const skinMat = new THREE.MeshPhysicalMaterial({{
              color: 0xdba98a,
              roughness: 0.52,
              metalness: 0.0,
              sheen: 0.25,
              sheenColor: new THREE.Color(0xffbfa0),
            }});
            const jacketMat = new THREE.MeshStandardMaterial({{
              color: 0x252b38,
              roughness: 0.86,
            }});

            const torso = new THREE.Mesh(new THREE.CapsuleGeometry(0.42, 0.75, 16, 32), jacketMat);
            torso.position.set(0, 0.65, -0.35);
            actor.add(torso);

            const head = new THREE.Mesh(new THREE.SphereGeometry(0.28, 36, 36), skinMat);
            head.scale.set(0.92, 1.08, 0.96);
            head.position.set(0, 1.42, -0.32);
            actor.add(head);
            scene.add(actor);

            // 3. Glowing golden hero prop casting warm amber key light onto face & hands
            const propGroup = new THREE.Group();
            propGroup.position.set(0.18, 1.08, 0.55);

            const orbMat = new THREE.MeshStandardMaterial({{
              color: 0xc92c2c,
              emissive: 0xff8c1a,
              emissiveIntensity: 2.1,
              roughness: 0.18,
              metalness: 0.35,
            }});
            const orb = new THREE.Mesh(new THREE.SphereGeometry(0.17, 36, 36), orbMat);
            propGroup.add(orb);

            const capMat = new THREE.MeshStandardMaterial({{
              color: 0xf4c259,
              metalness: 0.9,
              roughness: 0.22,
            }});
            const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.065, 0.07, 24), capMat);
            cap.position.y = 0.18;
            propGroup.add(cap);

            const propLight = new THREE.PointLight(0xffa438, 4.2, 6.0, 1.7);
            propGroup.add(propLight);
            scene.add(propGroup);

            // 4. Subtle drifting atmospheric dust motes
            const moteGeo = new THREE.BufferGeometry();
            const moteCount = 120;
            const motePos = new Float32Array(moteCount * 3);
            for (let i = 0; i < moteCount; i++) {{
              motePos[i * 3] = (Math.sin(i * 12.9898) * 43758.5453 % 1) * 4.0;
              motePos[i * 3 + 1] = Math.abs((Math.sin(i * 78.233) * 19341.12) % 1) * 2.8;
              motePos[i * 3 + 2] = ((Math.sin(i * 45.164) * 9123.7) % 1) * 3.0 - 1.0;
            }}
            moteGeo.setAttribute('position', new THREE.BufferAttribute(motePos, 3));
            const motes = new THREE.Points(
              moteGeo,
              new THREE.PointsMaterial({{ color: 0xffe4a8, size: 0.018, transparent: true, opacity: 0.45 }})
            );
            scene.add(motes);

            // Post-processing: selective bloom on the glowing focal prop
            const composer = new EffectComposer(renderer);
            composer.addPass(new RenderPass(scene, camera));
            composer.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), 0.55, 0.65, 0.78));

            // Deterministic render hook for Lemo-Opuscar / headless frame capture
            window.renderAt = function renderAt(t) {{
              const push = Math.min(1, t / 6.0);
              const ease = 1 - Math.pow(1 - push, 3);
              camera.position.set(0.06 * Math.sin(t * 0.4), 1.35 + 0.03 * Math.sin(t * 0.7), 3.6 - 1.15 * ease);
              camera.lookAt(0.05, 1.28, -0.1);
              head.rotation.y = 0.14 * Math.sin(t * 0.55);
              head.rotation.x = 0.08 + 0.03 * Math.sin(t * 0.9);
              propGroup.position.y = 1.06 + 0.025 * Math.sin(t * 1.4);
              propLight.intensity = 3.8 + 0.6 * Math.sin(t * 2.4);
              motes.rotation.y = t * 0.04;
              composer.render();
            }};

            // Live preview fallback when opened directly in a browser
            let start = performance.now();
            function loop(now) {{
              if (!window.__MANUAL_STEP__) {{
                window.renderAt((now - start) / 1000);
                requestAnimationFrame(loop);
              }}
            }}
            requestAnimationFrame(loop);
          </script>
        </body>
        </html>
        """
    )


def build_shell_script(slug: str, mode: str) -> str:
    fps = 24 if mode == "film" else 30
    return dedent(
        f"""\
        #!/usr/bin/env bash
        set -euo pipefail

        # Assemble rendered frames + narration/music into a broadcast-ready MP4 (-14 LUFS)
        FRAMES_DIR="${{1:-frames}}"
        AUDIO_IN="${{2:-audio/mix.wav}}"
        OUT_MP4="${{3:-{slug}.mp4}}"

        if [ ! -d "$FRAMES_DIR" ]; then
          echo "Error: frames directory '$FRAMES_DIR' not found." >&2
          echo "Render PNG frames (00001.png, 00002.png, ...) via Lemo-Opuscar core/render or Playwright first." >&2
          exit 1
        fi

        if [ -f "$AUDIO_IN" ]; then
          ffmpeg -y -framerate {fps} -i "$FRAMES_DIR/%05d.png" -i "$AUDIO_IN" \\
            -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium \\
            -af "loudnorm=I=-14:TP=-1.0:LRA=9" \\
            -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT_MP4"
        else
          ffmpeg -y -framerate {fps} -i "$FRAMES_DIR/%05d.png" \\
            -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium \\
            -movflags +faststart "$OUT_MP4"
        fi

        echo "Built $OUT_MP4"
        """
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a Zack 3D Narrative film project.")
    parser.add_argument("slug", help="Project folder slug (e.g. cursed-lantern)")
    parser.add_argument("--title", default="Untitled 3D Narrative", help="Film title")
    parser.add_argument("--mode", choices=["film", "short"], default="film", help="film=16:9, short=9:16")
    parser.add_argument("--out", default=".", help="Parent directory for the project")
    args = parser.parse_args()

    root = Path(args.out).resolve() / args.slug
    (root / "scene").mkdir(parents=True, exist_ok=True)
    (root / "audio").mkdir(parents=True, exist_ok=True)

    (root / "TREATMENT.md").write_text(build_treatment(args.title, args.slug, args.mode), encoding="utf-8")
    (root / "shots.json").write_text(json.dumps(build_shots(args.title, args.mode), indent=2) + "\n", encoding="utf-8")
    (root / "scene" / "index.html").write_text(build_three_scene(args.title, args.mode), encoding="utf-8")
    build_sh = root / "build.sh"
    build_sh.write_text(build_shell_script(args.slug, args.mode), encoding="utf-8")
    build_sh.chmod(0o755)

    print(f"Scaffolded Zack 3D Narrative project at: {root}")


if __name__ == "__main__":
    main()
