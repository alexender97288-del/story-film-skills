#!/usr/bin/env python3
"""Scaffold a new Pothi Myth Short (9:16 vertical 2D mythological Short) project.

Creates:
  - TREATMENT.md              (6-beat script plan + scripture source block)
  - script.json               (timed beat & two-tone caption blueprint)
  - generate_ass_captions.py  (builds two-tone white + gold ASS subtitle file)
  - scene/index.html          (1080x1920 Canvas 2D stage: scalloped frame, crimson sunburst,
                               top hook ribbon banner, sparkles, & neon-orange silhouette slash mode)
  - build.sh                  (ffmpeg 9:16 assembly + ASS caption burn-in + -14 LUFS audio master)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from textwrap import dedent


def build_treatment(title: str, slug: str, banner: str, lang: str) -> str:
    return dedent(
        f"""\
        # Treatment: {title}

        - **Slug:** `{slug}`
        - **Style:** `pothi-myth-short`
        - **Format:** `1080x1920` (9:16 Vertical Short, 30 fps)
        - **Language:** `{lang}`
        - **Opening Top Banner:** `{banner}`

        ## 1. 6-Beat Arc (45-60 s)
        1. **Paradox Hook (0-4 s):** _Shocking question or contradiction + top ribbon stamp._
        2. **Sacred Context (4-12 s):** _Hero introduction, devotion, or vow._
        3. **Escalation & Clash (12-28 s):** _Conflict builds -> switch to dark silhouette + neon-orange slash beat._
        4. **Turning Point (28-40 s):** _Force fails; wisdom or divine truth shines through._
        5. **Resolution & Grace (40-52 s):** _Humility wins; warm golden sunburst returns._
        6. **Moral Punchline + Comment CTA (52-60 s):** _Crisp contrast takeaway + engaging comment prompt._

        ## 2. Scripture / Literary Sources (Verify Before Publishing)
        - **Primary source:** _e.g., Shrimad Bhagavatam / Vaman Purana / Mahabharata (Book, Chapter)_
        - **Variant note:** _State transparently if combining accounts across texts._

        ## 3. Visual & Audio Plan
        - **Primary Palette:** Deep maroon `#3D080D`, royal crimson `#A81822`, temple gold `#F6B72B`, ink `#1A0A09`.
        - **Accent Jewel Tone:** Peacock teal `#1FA6A0` (necklaces / trim).
        - **Impact Mode:** Pitch silhouette `#0A0709` + neon orange-yellow diagonal slashes `#FF781F`.
        - **Audio:** Expressive storyteller narration (+11 dB over score), dhol/damaru + temple bell + bansuri resolution, mastered to `-14 LUFS`.
        """
    )


def build_script(title: str, banner: str, lang: str) -> dict:
    return {
        "title": title,
        "style": "pothi-myth-short",
        "language": lang,
        "width": 1080,
        "height": 1920,
        "fps": 30,
        "top_banner": banner,
        "handle_badge": "",
        "beats": [
            {
                "id": "beat-01",
                "mode": "sunburst",
                "start_sec": 0.0,
                "end_sec": 3.5,
                "banner": banner,
                "narration": "Opening paradox hook line.",
            },
            {
                "id": "beat-02",
                "mode": "slash_silhouette",
                "start_sec": 3.5,
                "end_sec": 6.5,
                "banner": "",
                "narration": "High-impact clash beat with neon-orange diagonal slashes.",
            },
            {
                "id": "beat-03",
                "mode": "sunburst",
                "start_sec": 6.5,
                "end_sec": 10.5,
                "banner": "BHAKTI!",
                "narration": "Warm golden resolution and moral punchline.",
            },
        ],
        "captions": [
            {"start": 0.0, "end": 1.7, "text": f"{banner.rstrip('!')} kha kar", "highlight": "kha"},
            {"start": 1.7, "end": 3.5, "text": "Shuru hua maha yuddh", "highlight": "yuddh"},
            {"start": 3.5, "end": 6.5, "text": "Hazaar saal tak ladai chali", "highlight": "Hazaar saal"},
            {"start": 6.5, "end": 10.5, "text": "Par jeet sirf bhakti se hui", "highlight": "bhakti"},
        ],
    }


def build_ass_generator() -> str:
    return dedent(
        """\
        #!/usr/bin/env python3
        \"\"\"Generate a two-tone white + amber-gold ASS subtitle file from script.json.\"\"\"

        from __future__ import annotations

        import json
        import sys
        from pathlib import Path


        def fmt_ass_time(seconds: float) -> str:
            cs = int(round(max(0.0, seconds) * 100))
            h, rem = divmod(cs, 360000)
            m, rem = divmod(rem, 6000)
            s, c = divmod(rem, 100)
            return f"{h}:{m:02d}:{s:02d}.{c:02d}"


        def highlight_text(text: str, highlight: str) -> str:
            if not highlight or highlight not in text:
                return text
            # ASS colors use &HBBGGRR& -> #FFB300 (amber-gold) is &H00B3FF&
            gold = r"{\\c&H00B3FF&}"
            white = r"{\\c&HFFFFFF&}"
            return text.replace(highlight, f"{gold}{highlight}{white}", 1)


        def main() -> None:
            if len(sys.argv) < 3:
                print("Usage: python3 generate_ass_captions.py script.json captions.ass", file=sys.stderr)
                sys.exit(1)

            data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
            out_path = Path(sys.argv[2])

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
                "Style: PothiCaption,Noto Sans Devanagari,68,&H00FFFFFF,&H0000B3FF,&H00070612,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,2,90,90,410,1",
                "",
                "[Events]",
                "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
                "",
            ])
            lines = [header]
            for cap in data.get("captions", []):
                start = fmt_ass_time(float(cap["start"]))
                end = fmt_ass_time(float(cap["end"]))
                styled = highlight_text(str(cap["text"]), str(cap.get("highlight", "")))
                lines.append(f"Dialogue: 0,{start},{end},PothiCaption,,0,0,0,,{styled}\\n")

            out_path.write_text("".join(lines), encoding="utf-8")
            print(f"Wrote {out_path} ({len(data.get('captions', []))} captions)")


        if __name__ == "__main__":
            main()
        """
    )


def build_canvas_stage(title: str, banner: str) -> str:
    return dedent(
        f"""\
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <title>{title} — Pothi Myth Short Stage (9:16)</title>
          <style>
            html, body {{
              margin: 0;
              width: 100%;
              height: 100%;
              overflow: hidden;
              background: #140406;
              display: grid;
              place-items: center;
            }}
            canvas {{
              height: 100vh;
              aspect-ratio: 9 / 16;
              display: block;
            }}
          </style>
        </head>
        <body>
          <canvas id="stage" width="1080" height="1920"></canvas>
          <script>
            const canvas = document.getElementById('stage');
            const ctx = canvas.getContext('2d');
            const W = 1080, H = 1920;

            function drawSunburstBackground(t) {{
              // Deep maroon vignette + golden core
              const grad = ctx.createRadialGradient(W / 2, H * 0.48, 40, W / 2, H * 0.48, H * 0.68);
              grad.addColorStop(0.0, '#F5B53A');
              grad.addColorStop(0.28, '#B81C24');
              grad.addColorStop(0.68, '#6B0C14');
              grad.addColorStop(1.0, '#2E0509');
              ctx.fillStyle = grad;
              ctx.fillRect(0, 0, W, H);

              // Slowly rotating crimson/gold rays
              ctx.save();
              ctx.translate(W / 2, H * 0.48);
              ctx.rotate(t * 0.07);
              const rays = 24;
              for (let i = 0; i < rays; i++) {{
                const a0 = (i / rays) * Math.PI * 2;
                const a1 = ((i + 0.46) / rays) * Math.PI * 2;
                ctx.beginPath();
                ctx.moveTo(0, 0);
                ctx.arc(0, 0, 1400, a0, a1);
                ctx.closePath();
                ctx.fillStyle = i % 2 === 0 ? 'rgba(255, 209, 92, 0.14)' : 'rgba(65, 6, 12, 0.18)';
                ctx.fill();
              }}
              ctx.restore();
            }}

            function drawSilhouetteSlashScene(t, localT) {{
              // Pitch silhouette impact beat with neon-orange diagonal slashes
              ctx.fillStyle = '#090608';
              ctx.fillRect(0, 0, W, H);

              const shakeX = Math.sin(localT * 62) * Math.max(0, 1 - localT * 1.4) * 16;
              const shakeY = Math.cos(localT * 54) * Math.max(0, 1 - localT * 1.4) * 12;
              ctx.save();
              ctx.translate(shakeX, shakeY);

              // Dark heroic silhouette + falling tilted crown
              ctx.fillStyle = '#151015';
              ctx.beginPath();
              ctx.ellipse(W * 0.5, H * 0.62, 165, 260, 0, 0, Math.PI * 2);
              ctx.fill();

              // Glowing diagonal orange-yellow slash beams
              const slashes = [
                {{ x1: 120, y1: 540, x2: 960, y2: 1120, delay: 0.0 }},
                {{ x1: 940, y1: 600, x2: 140, y2: 1280, delay: 0.12 }},
                {{ x1: 180, y1: 960, x2: 920, y2: 1460, delay: 0.24 }},
              ];
              for (const s of slashes) {{
                const p = Math.max(0, Math.min(1, (localT - s.delay) * 4.5));
                if (p <= 0) continue;
                const cx = s.x1 + (s.x2 - s.x1) * p;
                const cy = s.y1 + (s.y2 - s.y1) * p;
                ctx.save();
                ctx.lineCap = 'round';
                ctx.shadowColor = '#FF6E00';
                ctx.shadowBlur = 34;
                ctx.strokeStyle = '#FF7E14';
                ctx.lineWidth = 24;
                ctx.beginPath();
                ctx.moveTo(s.x1, s.y1);
                ctx.lineTo(cx, cy);
                ctx.stroke();

                ctx.strokeStyle = '#FFF4B8';
                ctx.lineWidth = 8;
                ctx.beginPath();
                ctx.moveTo(s.x1, s.y1);
                ctx.lineTo(cx, cy);
                ctx.stroke();
                ctx.restore();
              }}
              ctx.restore();
            }}

            function drawHeroPlaceholder(t) {{
              // Replace with your character SVG/PNG sprite rig — keeps chibi ~1:2.7 proportions
              const bob = Math.sin(t * 2.6) * 8;
              ctx.save();
              ctx.translate(W / 2, H * 0.54 + bob);

              // Bold outline style helper
              ctx.lineWidth = 8;
              ctx.strokeStyle = '#1B0B0A';

              // Red dhoti & gold armored torso
              ctx.fillStyle = '#C92028';
              ctx.beginPath();
              ctx.roundRect(-135, 115, 270, 220, 44);
              ctx.fill();
              ctx.stroke();

              const armorGrad = ctx.createLinearGradient(-120, -40, 120, 140);
              armorGrad.addColorStop(0, '#FFE07A');
              armorGrad.addColorStop(0.5, '#F2B22C');
              armorGrad.addColorStop(1, '#B86E14');
              ctx.fillStyle = armorGrad;
              ctx.beginPath();
              ctx.roundRect(-125, -45, 250, 180, 52);
              ctx.fill();
              ctx.stroke();

              // Teal beaded necklace accent
              ctx.fillStyle = '#1FA6A0';
              for (let i = -3; i <= 3; i++) {{
                ctx.beginPath();
                ctx.arc(i * 22, -26 + Math.abs(i) * 5, 12, 0, Math.PI * 2);
                ctx.fill();
                ctx.stroke();
              }}

              // Oversized chibi head
              ctx.fillStyle = '#E8A87C';
              ctx.beginPath();
              ctx.ellipse(0, -185, 145, 152, 0, 0, Math.PI * 2);
              ctx.fill();
              ctx.stroke();

              // Golden crown (mukut)
              ctx.fillStyle = armorGrad;
              ctx.beginPath();
              ctx.moveTo(-125, -280);
              ctx.lineTo(-95, -395);
              ctx.lineTo(-35, -335);
              ctx.lineTo(0, -430);
              ctx.lineTo(35, -335);
              ctx.lineTo(95, -395);
              ctx.lineTo(125, -280);
              ctx.closePath();
              ctx.fill();
              ctx.stroke();

              // Tilak & expressive eyes
              ctx.fillStyle = '#C81E24';
              ctx.beginPath();
              ctx.ellipse(0, -242, 8, 22, 0, 0, Math.PI * 2);
              ctx.fill();

              for (const side of [-1, 1]) {{
                ctx.fillStyle = '#FFFFFF';
                ctx.beginPath();
                ctx.ellipse(side * 52, -188, 26, 30, 0, 0, Math.PI * 2);
                ctx.fill();
                ctx.stroke();
                ctx.fillStyle = '#1B0B0A';
                ctx.beginPath();
                ctx.arc(side * 52, -184, 13, 0, Math.PI * 2);
                ctx.fill();
              }}
              ctx.restore();
            }}

            function drawSparkle(x, y, radius, alpha) {{
              if (alpha <= 0.01) return;
              ctx.save();
              ctx.translate(x, y);
              ctx.globalAlpha = alpha;
              ctx.shadowColor = '#FFE484';
              ctx.shadowBlur = 24;
              ctx.fillStyle = '#FFF7CC';
              ctx.beginPath();
              for (let i = 0; i < 8; i++) {{
                const r = i % 2 === 0 ? radius : radius * 0.22;
                const a = (i * Math.PI) / 4;
                const px = Math.cos(a) * r;
                const py = Math.sin(a) * r;
                if (i === 0) ctx.moveTo(px, py);
                else ctx.lineTo(px, py);
              }}
              ctx.closePath();
              ctx.fill();
              ctx.restore();
            }}

            function drawTopRibbon(label, t) {{
              if (!label) return;
              const pop = Math.min(1, t / 0.25);
              const scale = 0.85 + 0.15 * (1 + Math.sin(pop * Math.PI) * 0.14);
              ctx.save();
              ctx.translate(W / 2, 295);
              ctx.scale(scale, scale);

              const bw = 470, bh = 104, notch = 38;
              ctx.fillStyle = '#7A0D16';
              ctx.strokeStyle = '#F6C03C';
              ctx.lineWidth = 6;
              ctx.beginPath();
              ctx.moveTo(-bw / 2, -bh / 2);
              ctx.lineTo(bw / 2, -bh / 2);
              ctx.lineTo(bw / 2 - notch, 0);
              ctx.lineTo(bw / 2, bh / 2);
              ctx.lineTo(-bw / 2, bh / 2);
              ctx.lineTo(-bw / 2 + notch, 0);
              ctx.closePath();
              ctx.fill();
              ctx.stroke();

              ctx.fillStyle = '#FFFFFF';
              ctx.font = '900 58px "Noto Sans Devanagari", "Poppins", sans-serif';
              ctx.textAlign = 'center';
              ctx.textBaseline = 'middle';
              ctx.fillText(label, 0, 4);
              ctx.restore();
            }}

            function drawOrnateBorder() {{
              const pad = 26;
              ctx.save();
              ctx.strokeStyle = '#F2B938';
              ctx.lineWidth = 8;
              ctx.strokeRect(pad, pad, W - pad * 2, H - pad * 2);

              ctx.strokeStyle = '#6B0C14';
              ctx.lineWidth = 4;
              ctx.strokeRect(pad + 14, pad + 14, W - (pad + 14) * 2, H - (pad + 14) * 2);

              // Repeating gold scalloped beads along all four sides
              ctx.fillStyle = '#FFD563';
              const step = 36;
              for (let x = pad; x <= W - pad; x += step) {{
                for (const y of [pad, H - pad]) {{
                  ctx.beginPath();
                  ctx.arc(x, y, 6, 0, Math.PI * 2);
                  ctx.fill();
                }}
              }}
              for (let y = pad; y <= H - pad; y += step) {{
                for (const x of [pad, W - pad]) {{
                  ctx.beginPath();
                  ctx.arc(x, y, 6, 0, Math.PI * 2);
                  ctx.fill();
                }}
              }}
              ctx.restore();
            }}

            // Deterministic frame hook for Lemo-Opuscar / Playwright frame capture
            window.renderAt = function renderAt(t) {{
              ctx.clearRect(0, 0, W, H);
              if (t >= 3.5 && t < 6.5) {{
                drawSilhouetteSlashScene(t, t - 3.5);
              }} else {{
                drawSunburstBackground(t);
                drawHeroPlaceholder(t);
                const pulse = 0.55 + 0.45 * Math.sin(t * 5.0);
                drawSparkle(W * 0.72, H * 0.36, 46 * pulse, 0.9);
                drawSparkle(W * 0.27, H * 0.46, 30 * (1.2 - pulse), 0.7);
                drawTopRibbon(t < 3.5 ? '{banner}' : 'BHAKTI!', t < 3.5 ? t : t - 6.5);
              }}
              drawOrnateBorder();
            }};

            let start = performance.now();
            function loop(now) {{
              if (!window.__MANUAL_STEP__) {{
                window.renderAt(((now - start) / 1000) % 10.5);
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

        # Assemble 9:16 vertical frames + two-tone ASS captions + audio (-14 LUFS)
        FRAMES_DIR="${{1:-frames}}"
        AUDIO_IN="${{2:-audio/mix.wav}}"
        OUT_MP4="${{3:-{slug}.mp4}}"

        python3 generate_ass_captions.py script.json captions.ass

        if [ ! -d "$FRAMES_DIR" ]; then
          echo "Error: frames directory '$FRAMES_DIR' not found." >&2
          echo "Render 1080x1920 PNG frames (00001.png, ...) via Lemo-Opuscar core/render or Playwright first." >&2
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

        echo "Built $OUT_MP4"
        """
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a Pothi Myth Short (9:16) project.")
    parser.add_argument("slug", help="Project folder slug (e.g. prahlad-bhakti)")
    parser.add_argument("--title", default="Untitled Mythological Short", help="Short title")
    parser.add_argument("--banner", default="SHAPATH!", help="Opening top ribbon hook word(s)")
    parser.add_argument("--lang", default="hi", help="Language code: hi, hinglish, or en")
    parser.add_argument("--out", default=".", help="Parent directory for the project")
    args = parser.parse_args()

    root = Path(args.out).resolve() / args.slug
    (root / "scene").mkdir(parents=True, exist_ok=True)
    (root / "audio").mkdir(parents=True, exist_ok=True)

    (root / "TREATMENT.md").write_text(
        build_treatment(args.title, args.slug, args.banner, args.lang), encoding="utf-8"
    )
    (root / "script.json").write_text(
        json.dumps(build_script(args.title, args.banner, args.lang), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    gen_ass = root / "generate_ass_captions.py"
    gen_ass.write_text(build_ass_generator(), encoding="utf-8")
    gen_ass.chmod(0o755)

    (root / "scene" / "index.html").write_text(build_canvas_stage(args.title, args.banner), encoding="utf-8")

    build_sh = root / "build.sh"
    build_sh.write_text(build_shell_script(args.slug), encoding="utf-8")
    build_sh.chmod(0o755)

    print(f"Scaffolded Pothi Myth Short project at: {root}")


if __name__ == "__main__":
    main()
