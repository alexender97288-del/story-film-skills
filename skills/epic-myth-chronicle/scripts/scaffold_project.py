#!/usr/bin/env python3
"""Scaffold an Epic Myth Chronicle (9:16 vertical 2D vector + map cutaway Short) project.

Creates:
  - TREATMENT.md         (5-part epic chronicle script plan)
  - SOURCES.md           (multi-source scholarly citation & tradition transparency template)
  - script.json          (timed scenes + 1-2 word alternating white/yellow caption cues)
  - generate_epic_ass.py (generates bold 1-2 word alternating white/yellow ASS captions)
  - scene/index.html     (1080x1920 Canvas 2D stage: fiery radial hook + 3-tier stacked title,
                          moonlit night scene, parting-cloud animated vector map, paper grain)
  - build.sh             (watermark-free ffmpeg 9:16 assembly + ASS burn-in + -14 LUFS audio)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from textwrap import dedent


def build_treatment(title: str, slug: str, hook_lead: str, hook_gold: str, hook_white: str) -> str:
    return dedent(
        f"""\
        # Treatment: {title}

        - **Slug:** `{slug}`
        - **Style:** `epic-myth-chronicle` (`1080x1920`, 9:16 vertical, 30 fps)
        - **3-Tier Stacked Hook Title:**
          - Lead-in (white): `{hook_lead}`
          - Focal stat/phrase (yellow-gold): `{hook_gold}`
          - Punchline (white): `{hook_white}`
        - **Tone:** Serious, gripping, cinematic epic chronicle (NO comedy, NO watermarks, NO borders)

        ## 5-Stage Chronicle Structure (55-75 s)
        1. **Staggered Mystery Hook (0-5 s):** Fiery confrontation tableau + 3-tier stacked hook title in upper third.
        2. **Escalating Questions (5-15 s):** Stack 2-3 razor-sharp questions establishing the unstoppable stakes.
        3. **Hidden Origin Reveal (15-32 s):** Shift to moonlit indigo-magenta scene or saffron arched-halo portrait revealing the surprising root cause.
        4. **Geographic Scale Cutaway (32-52 s):** Parting white clouds reveal the textured teal-sea & sandy-tan vector map connecting legend to geography.
        5. **Cliffhanger & Part Tease (52-65 s):** Close with a mystery question for comments and a serialized hook for the next part.
        """
    )


def build_sources(title: str) -> str:
    return dedent(
        f"""\
        # Scholarly Sources — {title}

        ## Primary Scriptural References
        - **Primary Text 1:** _e.g., Mahabharata, Shanti Parva, Section 49 — specific episode details._
        - **Primary Text 2:** _e.g., Mahabharata, Vana Parva, Sections 116-117 — cross-checked details._
        - **Primary Text 3:** _e.g., Srimad Bhagavatam, Skandha 9, Chapters 15-16 — parallel details._

        ## Later Puranic / Oral Tradition Notes
        - Flag any detail coming from popular retellings (not found in the primary sections above) by saying `"kehte hain"` / `"tradition says"` in narration and documenting it here.

        ## Adaptation Transparency Note
        - Simplified retelling for a short-form chronicle; note any textual divergences across Parvas/Puranas and any omitted graphic episodes.
        """
    )


def build_script(title: str, hook_lead: str, hook_gold: str, hook_white: str) -> dict:
    return {
        "title": title,
        "style": "epic-myth-chronicle",
        "width": 1080,
        "height": 1920,
        "fps": 30,
        "hook_title": {"lead": hook_lead, "gold": hook_gold, "white": hook_white},
        "scenes": [
            {"id": "s01_hook", "mode": "fiery_clash", "start_sec": 0.0, "end_sec": 3.5},
            {"id": "s02_portrait", "mode": "saffron_portrait", "start_sec": 3.5, "end_sec": 6.5},
            {"id": "s03_moon", "mode": "moonlit_night", "start_sec": 6.5, "end_sec": 9.5},
            {"id": "s04_map", "mode": "cloud_map", "start_sec": 9.5, "end_sec": 13.0},
        ],
        "captions": [
            {"start": 0.0, "end": 0.9, "text": "EK BRAHMIN...", "accent": False},
            {"start": 0.9, "end": 1.8, "text": "21 BAAR!", "accent": True},
            {"start": 1.8, "end": 2.7, "text": "PAR KYUN?", "accent": False},
            {"start": 3.5, "end": 4.8, "text": "KHEER KI", "accent": False},
            {"start": 4.8, "end": 6.0, "text": "EK KATORI!", "accent": True},
            {"start": 9.5, "end": 11.2, "text": "BHARAT KE", "accent": False},
            {"start": 11.2, "end": 13.0, "text": "NAQSHE PAR!", "accent": True},
        ],
    }


def build_ass_script() -> str:
    return dedent(
        """\
        #!/usr/bin/env python3
        \"\"\"Generate 1-2 word alternating white & bright-yellow ASS captions from script.json.\"\"\"

        from __future__ import annotations

        import json
        import sys
        from pathlib import Path


        def fmt_ass(sec: float) -> str:
            cs = int(round(max(0.0, sec) * 100))
            h, rem = divmod(cs, 360000)
            m, rem = divmod(rem, 6000)
            s, c = divmod(rem, 100)
            return f"{h}:{m:02d}:{s:02d}.{c:02d}"


        def main() -> None:
            if len(sys.argv) < 3:
                print("Usage: python3 generate_epic_ass.py script.json captions.ass", file=sys.stderr)
                sys.exit(1)

            data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
            header = "\\n".join([
                "[Script Info]",
                "ScriptType: v4.00+",
                "PlayResX: 1080",
                "PlayResY: 1920",
                "WrapStyle: 2",
                "ScaledBorderAndShadow: yes",
                "",
                "[V4+ Styles]",
                "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
                "Style: EpicPop,Poppins,74,&H00FFFFFF,&H0026D4FF,&H00080808,&H90000000,-1,0,0,0,100,100,1,0,1,7,4,2,70,70,380,1",
                "",
                "[Events]",
                "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
                "",
            ])

            lines = [header]
            for cap in data.get("captions", []):
                st = fmt_ass(float(cap["start"]))
                en = fmt_ass(float(cap["end"]))
                txt = str(cap["text"])
                if cap.get("accent"):
                    # Bright yellow-gold #FFD426 -> &H26D4FF&
                    txt = r"{\\c&H26D4FF&\\fscx108\\fscy108}" + txt
                lines.append(f"Dialogue: 0,{st},{en},EpicPop,,0,0,0,,{txt}\\n")

            out_path = Path(sys.argv[2])
            out_path.write_text("".join(lines), encoding="utf-8")
            print(f"Wrote {out_path} ({len(lines) - 1} epic caption pops)")


        if __name__ == "__main__":
            main()
        """
    )


def build_canvas_stage(title: str, hook_lead: str, hook_gold: str, hook_white: str) -> str:
    return dedent(
        f"""\
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <title>{title} — Epic Myth Chronicle Stage (9:16)</title>
          <style>
            html, body {{
              margin: 0; width: 100%; height: 100%; overflow: hidden;
              background: #12080a; display: grid; place-items: center;
            }}
            canvas {{ height: 100vh; aspect-ratio: 9 / 16; display: block; }}
          </style>
        </head>
        <body>
          <canvas id="stage" width="1080" height="1920"></canvas>
          <script>
            const canvas = document.getElementById('stage');
            const ctx = canvas.getContext('2d');
            const W = 1080, H = 1920;

            function drawVignette() {{
              const topG = ctx.createLinearGradient(0, 0, 0, 340);
              topG.addColorStop(0, 'rgba(10, 4, 8, 0.72)');
              topG.addColorStop(1, 'rgba(10, 4, 8, 0)');
              ctx.fillStyle = topG;
              ctx.fillRect(0, 0, W, 340);

              const botG = ctx.createLinearGradient(0, H - 420, 0, H);
              botG.addColorStop(0, 'rgba(10, 4, 8, 0)');
              botG.addColorStop(1, 'rgba(10, 4, 8, 0.80)');
              ctx.fillStyle = botG;
              ctx.fillRect(0, H - 420, W, 420);
            }}

            function draw3TierHookTitle(localT) {{
              const pop = Math.min(1, localT / 0.25);
              ctx.save();
              ctx.translate(W / 2, 260);
              ctx.scale(0.92 + 0.08 * pop, 0.92 + 0.08 * pop);
              ctx.textAlign = 'center';
              ctx.textBaseline = 'middle';
              ctx.lineJoin = 'round';
              ctx.strokeStyle = '#0A0608';

              ctx.font = '800 44px "Poppins", sans-serif';
              ctx.lineWidth = 10;
              ctx.strokeText('{hook_lead}', 0, -90);
              ctx.fillStyle = '#FFFFFF';
              ctx.fillText('{hook_lead}', 0, -90);

              ctx.font = '900 116px "Poppins", sans-serif';
              ctx.lineWidth = 16;
              ctx.strokeText('{hook_gold}', 0, 0);
              ctx.fillStyle = '#FFD426';
              ctx.fillText('{hook_gold}', 0, 0);

              ctx.font = '900 94px "Poppins", sans-serif';
              ctx.lineWidth = 14;
              ctx.strokeText('{hook_white}', 0, 96);
              ctx.fillStyle = '#FFFFFF';
              ctx.fillText('{hook_white}', 0, 96);
              ctx.restore();
            }}

            function drawFieryClash(t) {{
              const bg = ctx.createRadialGradient(W * 0.58, H * 0.55, 60, W * 0.55, H * 0.52, 1100);
              bg.addColorStop(0, '#F7B733');
              bg.addColorStop(0.45, '#D94E18');
              bg.addColorStop(0.85, '#3E1117');
              bg.addColorStop(1, '#1A080C');
              ctx.fillStyle = bg;
              ctx.fillRect(0, 0, W, H);
              drawVignette();
              draw3TierHookTitle(t);
            }}

            function drawSaffronPortrait(t) {{
              ctx.fillStyle = '#586E82';
              ctx.fillRect(0, 0, W, H);
              // Arched warm saffron halo
              ctx.fillStyle = '#E87A24';
              ctx.beginPath();
              ctx.arc(W / 2, H * 0.44, 420, Math.PI, 0);
              ctx.lineTo(W / 2 + 420, H);
              ctx.lineTo(W / 2 - 420, H);
              ctx.closePath();
              ctx.fill();
              drawVignette();
            }}

            function drawMoonlitNight(t) {{
              const sky = ctx.createLinearGradient(0, 0, 0, H);
              sky.addColorStop(0, '#161138');
              sky.addColorStop(0.55, '#592149');
              sky.addColorStop(1, '#1E0D1B');
              ctx.fillStyle = sky;
              ctx.fillRect(0, 0, W, H);

              // Stark white full moon
              ctx.save();
              ctx.shadowColor = '#FFFFFF';
              ctx.shadowBlur = 45;
              ctx.fillStyle = '#FFFDF8';
              ctx.beginPath();
              ctx.arc(W * 0.5, H * 0.25, 110, 0, Math.PI * 2);
              ctx.fill();
              ctx.restore();
              drawVignette();
            }}

            function drawCloudMapCutaway(localT) {{
              // Textured teal sea
              ctx.fillStyle = '#2B7A8C';
              ctx.fillRect(0, 0, W, H);

              // Stylized sandy-tan triangular subcontinent landmass
              ctx.fillStyle = '#DFC39B';
              ctx.beginPath();
              ctx.moveTo(210, 560);
              ctx.lineTo(870, 580);
              ctx.lineTo(540, 1460);
              ctx.closePath();
              ctx.fill();

              // Minimal geometric mountain markers
              const peaks = [[430, 820, '#4E7D4A'], [530, 790, '#B3562D'], [620, 860, '#4E7D4A'], [510, 1080, '#B3562D']];
              for (const [px, py, col] of peaks) {{
                ctx.fillStyle = col;
                ctx.beginPath();
                ctx.moveTo(px - 45, py + 45);
                ctx.lineTo(px, py - 35);
                ctx.lineTo(px + 45, py + 45);
                ctx.closePath();
                ctx.fill();
              }}

              // Parting white cut-out cloud banks
              const p = Math.min(1, localT / 1.4);
              const ease = 1 - Math.pow(1 - p, 3);
              const shift = ease * 460;
              ctx.fillStyle = '#F8F9FA';
              for (const side of [-1, 1]) {{
                ctx.save();
                ctx.translate(W / 2 + side * (120 + shift), H * 0.52);
                for (let i = -3; i <= 3; i++) {{
                  ctx.beginPath();
                  ctx.arc(side * 60, i * 170, 175, 0, Math.PI * 2);
                  ctx.fill();
                }}
                ctx.restore();
              }}
              drawVignette();
            }}

            window.renderAt = function renderAt(t) {{
              if (t < 3.5) drawFieryClash(t);
              else if (t < 6.5) drawSaffronPortrait(t - 3.5);
              else if (t < 9.5) drawMoonlitNight(t - 6.5);
              else drawCloudMapCutaway(t - 9.5);
            }};

            let start = performance.now();
            function loop(now) {{
              if (!window.__MANUAL_STEP__) {{
                window.renderAt(((now - start) / 1000) % 13.0);
                requestAnimationFrame(loop);
              }}
            }}
            requestAnimationFrame(loop);
          </script>
        </body>
        </html>
        """
    )


def build_shell_script(slug: str) -> str:
    return dedent(
        f"""\
        #!/usr/bin/env bash
        set -euo pipefail

        FRAMES_DIR="${{1:-frames}}"
        AUDIO_IN="${{2:-audio/mix.wav}}"
        OUT_MP4="${{3:-{slug}.mp4}}"

        python3 generate_epic_ass.py script.json captions.ass

        if [ ! -d "$FRAMES_DIR" ]; then
          echo "Error: frames directory '$FRAMES_DIR' not found." >&2
          exit 1
        fi

        if [ -f "$AUDIO_IN" ]; then
          ffmpeg -y -framerate 30 -i "$FRAMES_DIR/%05d.png" -i "$AUDIO_IN" \\
            -vf "ass=captions.ass" \\
            -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium \\
            -af "loudnorm=I=-14:TP=-1.0:LRA=9" \\
            -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT_MP4"
        else
          ffmpeg -y -framerate 30 -i "$FRAMES_DIR/%05d.png" \\
            -vf "ass=captions.ass" \\
            -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium \\
            -movflags +faststart "$OUT_MP4"
        fi

        echo "Built watermark-free Epic Myth Chronicle: $OUT_MP4"
        """
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold an Epic Myth Chronicle (9:16) project.")
    parser.add_argument("slug", help="Project folder slug (e.g. parshuram-part2)")
    parser.add_argument("--title", default="Untitled Epic Chronicle", help="Episode title")
    parser.add_argument("--hook-lead", default="MAA KE 21 AANSU...", help="Top small white lead-in line")
    parser.add_argument("--hook-gold", default="21 BAAR", help="Large yellow-gold center line")
    parser.add_argument("--hook-white", default="SANHAAR!", help="Large white punchline")
    parser.add_argument("--out", default=".", help="Parent directory")
    args = parser.parse_args()

    root = Path(args.out).resolve() / args.slug
    (root / "scene").mkdir(parents=True, exist_ok=True)
    (root / "audio").mkdir(parents=True, exist_ok=True)

    (root / "TREATMENT.md").write_text(
        build_treatment(args.title, args.slug, args.hook_lead, args.hook_gold, args.hook_white), encoding="utf-8"
    )
    (root / "SOURCES.md").write_text(build_sources(args.title), encoding="utf-8")
    (root / "script.json").write_text(
        json.dumps(build_script(args.title, args.hook_lead, args.hook_gold, args.hook_white), indent=2) + "\n",
        encoding="utf-8",
    )

    gen_ass = root / "generate_epic_ass.py"
    gen_ass.write_text(build_ass_script(), encoding="utf-8")
    gen_ass.chmod(0o755)

    (root / "scene" / "index.html").write_text(
        build_canvas_stage(args.title, args.hook_lead, args.hook_gold, args.hook_white), encoding="utf-8"
    )

    build_sh = root / "build.sh"
    build_sh.write_text(build_shell_script(args.slug), encoding="utf-8")
    build_sh.chmod(0o755)

    print(f"Scaffolded Epic Myth Chronicle project at: {root}")


if __name__ == "__main__":
    main()
