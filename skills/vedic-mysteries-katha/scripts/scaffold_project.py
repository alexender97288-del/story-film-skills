#!/usr/bin/env python3
"""Scaffold a Vedic Mysteries (@Vedicmystrieshindu) Hindi katha video project.

Creates:
  - TREATMENT.md             (locked 6-step Vedic Mysteries formula + delivery checklist)
  - script.json              (2-4s scene beats, stitched banners, GUDH RAHASYA & word timings)
  - generate_karaoke_ass.py  (word-by-word Hinglish karaoke ASS: yellow/orange + enlarged active word)
  - generate_voice.py        (ElevenLabs Neel U0iRLfcgFCmC8EFrLXl6 / eleven_v4 narration helper)
  - scene/index.html         (2D paper-cutout stitched-patchwork felt-applique Canvas stage)
  - build.sh                 (watermark-free ffmpeg assembly + karaoke burn-in + -14 LUFS audio)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from textwrap import dedent


def build_treatment(title: str, slug: str, hook_banner: str, source: str, mode: str) -> str:
    fmt = "1080x1920 (9:16 Short, 60-75s)" if mode == "short" else "1920x1080 (16:9 Long Katha, 9-12 min)"
    comedy_count = "2-3 light beats" if mode == "short" else "4-6 light beats"
    return dedent(
        f"""\
        # Treatment: {title}

        - **Channel:** Vedic mysteries (`@Vedicmystrieshindu`) — video file ONLY (no title/description burned in; Nick handles upload/thumbnail)
        - **Slug:** `{slug}`
        - **Format:** {fmt}
        - **Scripture Source:** {source} (present as tradition; NO invented shlokas or fake verses)
        - **Opening Hook Banner:** `{hook_banner}`
        - **Narrator Voice:** ElevenLabs **Neel** (`U0iRLfcgFCmC8EFrLXl6`, `eleven_v4`)

        ## Locked 6-Step Script Plan
        1. **Hook (0-2 s):** Shocking curiosity question stating the ending mystery first, matching `{hook_banner}`. Zero intro, zero channel name.
        2. **Rewind (2-45 s):** Scene-by-scene storytelling (`2-4 s` per beat, each with its own stitched Hinglish Roman CAPS top banner).
        3. **Comedy Jist ({comedy_count}):** Light situational humor, exaggerated chibi expressions, Narad Ji / side-character one-liners on proud characters learning a lesson. **NEVER mock gods. NEVER any comedy line about Maa Dhumavati.**
        4. **GUDH RAHASYA (woven between scenes):** Small `"GUDH RAHASYA"` stitched banner mid-story explaining inner/symbolic meaning (mind, ego, karma, kundalini) in simple Hinglish as traditional interpretation.
        5. **Seekh:** Crisp one-line life lesson.
        6. **End Callback + CTA:** Return to opening hook scene now explained -> exact subscribe line: `"Roz aisi hi katha ke liye subscribe kar lo!"` -> A/B comment question answerable in one letter (`"Sirf A ya B likh do!"`).

        ## Delivery Checklist
        - [ ] Hook in first 2 seconds, stitched banner matches hook
        - [ ] Neel narration (Hindi), loud and clear above light veena/bansuri music
        - [ ] Flat 2D paper-cutout / stitched-patchwork felt-applique chibi style (dashed white stitch outlines)
        - [ ] Word-by-word Hinglish karaoke subtitles (white, active keyword yellow/orange & enlarged)
        - [ ] Comedy jist present; zero mockery of deities; nothing comic about Maa Dhumavati
        - [ ] GUDH RAHASYA beat(s) woven between scenes
        - [ ] Seekh + `"Roz aisi hi katha ke liye subscribe kar lo!"` + A/B question at end
        - [ ] Faithful to `{source}`; no watermark; no title/description text burned in
        """
    )


def build_script(title: str, hook_banner: str, source: str, mode: str) -> dict:
    width, height = (1080, 1920) if mode == "short" else (1920, 1080)
    return {
        "title": title,
        "style": "vedic-mysteries-katha",
        "mode": mode,
        "width": width,
        "height": height,
        "fps": 30,
        "source_text": source,
        "voice": {
            "provider": "elevenlabs",
            "name": "Neel",
            "voice_id": "U0iRLfcgFCmC8EFrLXl6",
            "model_id": "eleven_v4",
        },
        "scenes": [
            {
                "id": "scene-01",
                "type": "hook",
                "start_sec": 0.0,
                "end_sec": 3.0,
                "banner": hook_banner,
                "backdrop": "saffron_sunburst",
                "show_source_book": False,
                "narration_hi": "Hook curiosity question stating the ending mystery in first 2 seconds.",
                "karaoke_words": [
                    {"word": "EK", "start": 0.0, "end": 0.35},
                    {"word": "PAKSHI", "start": 0.35, "end": 0.85},
                    {"word": "DEVTAON", "start": 0.85, "end": 1.45},
                    {"word": "SE", "start": 1.45, "end": 1.75},
                    {"word": "AMRIT", "start": 1.75, "end": 2.3},
                    {"word": "LE GAYA?!", "start": 2.3, "end": 3.0},
                ],
            },
            {
                "id": "scene-02",
                "type": "rewind",
                "start_sec": 3.0,
                "end_sec": 6.5,
                "banner": "SHURUAT KAHAN SE HUI?",
                "backdrop": "forest_ashram",
                "show_source_book": True,
                "narration_hi": "Rewind to the scripture beginning and name the source text.",
                "karaoke_words": [
                    {"word": "YEH", "start": 3.0, "end": 3.4},
                    {"word": "KATHA", "start": 3.4, "end": 3.95},
                    {"word": "SHURU", "start": 3.95, "end": 4.45},
                    {"word": "HOTI", "start": 4.45, "end": 4.95},
                    {"word": "HAI", "start": 4.95, "end": 5.3},
                    {"word": "SHART SE", "start": 5.3, "end": 6.5},
                ],
            },
            {
                "id": "scene-03",
                "type": "gudh_rahasya",
                "start_sec": 6.5,
                "end_sec": 10.0,
                "banner": "GUDH RAHASYA",
                "backdrop": "mystical_indigo",
                "show_source_book": False,
                "narration_hi": "Parampara ke anusaar iska andar ka arth hai ahankaar par vijay.",
                "karaoke_words": [
                    {"word": "ISKA", "start": 6.5, "end": 7.0},
                    {"word": "ARTH", "start": 7.0, "end": 7.5},
                    {"word": "HAI", "start": 7.5, "end": 7.85},
                    {"word": "AHANKAAR", "start": 7.85, "end": 8.85},
                    {"word": "PAR VIJAY", "start": 8.85, "end": 10.0},
                ],
            },
            {
                "id": "scene-04",
                "type": "cta_end",
                "start_sec": 10.0,
                "end_sec": 14.0,
                "banner": "A YA B LIKH DO!",
                "backdrop": "saffron_sunburst",
                "show_source_book": False,
                "narration_hi": "Roz aisi hi katha ke liye subscribe kar lo! A — Sahi tha. B — Kathor tha. Sirf A ya B likh do!",
                "karaoke_words": [
                    {"word": "ROZ", "start": 10.0, "end": 10.45},
                    {"word": "AISI HI", "start": 10.45, "end": 11.05},
                    {"word": "KATHA KE LIYE", "start": 11.05, "end": 12.1},
                    {"word": "SUBSCRIBE", "start": 12.1, "end": 13.05},
                    {"word": "KAR LO!", "start": 13.05, "end": 14.0},
                ],
            },
        ],
    }


def build_karaoke_script() -> str:
    return dedent(
        """\
        #!/usr/bin/env python3
        \"\"\"Build word-by-word Hinglish Roman karaoke ASS subtitles from script.json.

        Inactive words stay white; the currently spoken word turns yellow/orange (&H00A5FF&)
        and enlarges (118%) with a thick dark outline for crisp mobile readability.
        \"\"\"

        from __future__ import annotations

        import json
        import sys
        from pathlib import Path


        def fmt_ass(seconds: float) -> str:
            cs = int(round(max(0.0, seconds) * 100))
            h, rem = divmod(cs, 360000)
            m, rem = divmod(rem, 6000)
            s, c = divmod(rem, 100)
            return f"{h}:{m:02d}:{s:02d}.{c:02d}"


        def chunk_words(words: list[dict], max_words: int = 4) -> list[list[dict]]:
            return [words[i : i + max_words] for i in range(0, len(words), max_words)]


        def main() -> None:
            if len(sys.argv) < 3:
                print("Usage: python3 generate_karaoke_ass.py script.json karaoke.ass", file=sys.stderr)
                sys.exit(1)

            data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
            w = int(data.get("width", 1080))
            h = int(data.get("height", 1920))
            margin_v = 390 if h > w else 90
            font_size = 66 if h > w else 54

            header = "\\n".join([
                "[Script Info]",
                "ScriptType: v4.00+",
                f"PlayResX: {w}",
                f"PlayResY: {h}",
                "WrapStyle: 2",
                "ScaledBorderAndShadow: yes",
                "",
                "[V4+ Styles]",
                "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
                f"Style: VedicKaraoke,Poppins,{font_size},&H00FFFFFF,&H0000A5FF,&H000A0D1A,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,2,80,80,{margin_v},1",
                "",
                "[Events]",
                "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
                "",
            ])

            active_on = r"{\\c&H00A5FF&\\fscx118\\fscy118}"
            active_off = r"{\\c&HFFFFFF&\\fscx100\\fscy100}"

            events: list[str] = [header]
            for scene in data.get("scenes", []):
                words = scene.get("karaoke_words", [])
                for group in chunk_words(words, max_words=4):
                    for idx, item in enumerate(group):
                        start = fmt_ass(float(item["start"]))
                        end = fmt_ass(float(item["end"]))
                        rendered = []
                        for j, token in enumerate(group):
                            txt = str(token["word"])
                            if j == idx:
                                rendered.append(f"{active_on}{txt}{active_off}")
                            else:
                                rendered.append(txt)
                        events.append(f"Dialogue: 0,{start},{end},VedicKaraoke,,0,0,0,,{' '.join(rendered)}\\n")

            out_path = Path(sys.argv[2])
            out_path.write_text("".join(events), encoding="utf-8")
            print(f"Wrote {out_path} ({len(events) - 1} karaoke cues)")


        if __name__ == "__main__":
            main()
        """
    )


def build_voice_script() -> str:
    return dedent(
        """\
        #!/usr/bin/env python3
        \"\"\"Synthesize Hindi narration using locked ElevenLabs voice 'Neel' (eleven_v4).

        Reads ELEVENLABS_API_KEY from the environment. If unset, exits with a clear fallback
        notice so the producer knows to use the deepest dramatic Hindi male narrator voice
        available and mention it in one line on delivery.
        \"\"\"

        from __future__ import annotations

        import json
        import os
        import sys
        import urllib.request
        from pathlib import Path

        VOICE_ID = "U0iRLfcgFCmC8EFrLXl6"
        MODEL_ID = "eleven_v4"


        def main() -> None:
            if len(sys.argv) < 3:
                print("Usage: python3 generate_voice.py script.json audio/narration.mp3", file=sys.stderr)
                sys.exit(1)

            api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
            if not api_key:
                print(
                    "ELEVENLABS_API_KEY not set: ElevenLabs Neel is unavailable. "
                    "Use the deepest dramatic Hindi male narrator voice available and note this in one line on delivery.",
                    file=sys.stderr,
                )
                sys.exit(2)

            data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
            narration_text = " ".join(
                str(s.get("narration_hi", "")).strip() for s in data.get("scenes", []) if s.get("narration_hi")
            )
            if not narration_text:
                print("Error: no narration_hi lines found in script.json", file=sys.stderr)
                sys.exit(1)

            payload = json.dumps(
                {
                    "text": narration_text,
                    "model_id": MODEL_ID,
                    "voice_settings": {
                        "stability": 0.45,
                        "similarity_boost": 0.80,
                        "style": 0.35,
                        "use_speaker_boost": True,
                    },
                }
            ).encode("utf-8")

            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}",
                data=payload,
                headers={
                    "xi-api-key": api_key,
                    "Content-Type": "application/json",
                    "Accept": "audio/mpeg",
                },
                method="POST",
            )
            out_path = Path(sys.argv[2])
            out_path.parent.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(req, timeout=120) as resp:
                out_path.write_bytes(resp.read())
            print(f"Synthesized Neel narration -> {out_path}")


        if __name__ == "__main__":
            main()
        """
    )


def build_canvas_stage(title: str, hook_banner: str, source: str, mode: str) -> str:
    width, height = (1080, 1920) if mode == "short" else (1920, 1080)
    aspect_css = "9 / 16" if mode == "short" else "16 / 9"
    return dedent(
        f"""\
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8" />
          <title>{title} — Vedic Mysteries Stitched-Cutout Stage</title>
          <style>
            html, body {{
              margin: 0;
              width: 100%;
              height: 100%;
              overflow: hidden;
              background: #140f24;
              display: grid;
              place-items: center;
            }}
            canvas {{
              max-width: 100vw;
              max-height: 100vh;
              aspect-ratio: {aspect_css};
              display: block;
            }}
          </style>
        </head>
        <body>
          <canvas id="stage" width="{width}" height="{height}"></canvas>
          <script>
            const canvas = document.getElementById('stage');
            const ctx = canvas.getContext('2d');
            const W = {width}, H = {height};

            // Felt-applique helper: fills a path with soft paper drop shadow + dashed white stitch inset
            function drawStitchedPatch(drawPathFn, fillStyle, stitchDash = [11, 8]) {{
              ctx.save();
              ctx.shadowColor = 'rgba(18, 10, 28, 0.30)';
              ctx.shadowBlur = 14;
              ctx.shadowOffsetX = 6;
              ctx.shadowOffsetY = 9;
              ctx.fillStyle = fillStyle;
              drawPathFn();
              ctx.fill();
              ctx.restore();

              ctx.save();
              ctx.strokeStyle = '#FFFDF5';
              ctx.lineWidth = 4;
              ctx.lineCap = 'round';
              ctx.setLineDash(stitchDash);
              drawPathFn();
              ctx.stroke();
              ctx.restore();
            }}

            function drawBackdrop(kind, t) {{
              const grad = ctx.createLinearGradient(0, 0, 0, H);
              if (kind === 'mystical_indigo') {{
                grad.addColorStop(0, '#1B144A');
                grad.addColorStop(0.55, '#3E1C78');
                grad.addColorStop(1, '#1A0F3B');
              }} else if (kind === 'forest_ashram') {{
                grad.addColorStop(0, '#38BDF8');
                grad.addColorStop(0.55, '#FEF3C7');
                grad.addColorStop(1, '#15803D');
              }} else {{
                grad.addColorStop(0, '#B91C1C');
                grad.addColorStop(0.5, '#F59E0B');
                grad.addColorStop(1, '#7C2D12');
              }}
              ctx.fillStyle = grad;
              ctx.fillRect(0, 0, W, H);

              // Radiating sunburst rays
              ctx.save();
              ctx.translate(W / 2, H * 0.46);
              ctx.rotate(t * 0.09);
              const rays = 20;
              for (let i = 0; i < rays; i++) {{
                const a0 = (i / rays) * Math.PI * 2;
                const a1 = ((i + 0.45) / rays) * Math.PI * 2;
                ctx.beginPath();
                ctx.moveTo(0, 0);
                ctx.arc(0, 0, Math.max(W, H), a0, a1);
                ctx.closePath();
                ctx.fillStyle = kind === 'mystical_indigo'
                  ? 'rgba(250, 204, 21, 0.10)'
                  : 'rgba(255, 250, 220, 0.16)';
                ctx.fill();
              }}
              ctx.restore();

              // Dashed circular divine halo
              ctx.save();
              ctx.translate(W / 2, H * 0.44);
              ctx.rotate(-t * 0.18);
              ctx.strokeStyle = kind === 'mystical_indigo' ? '#FACC15' : 'rgba(255, 248, 220, 0.85)';
              ctx.lineWidth = 6;
              ctx.setLineDash([18, 14]);
              ctx.beginPath();
              ctx.arc(0, 0, Math.min(W, H) * 0.28, 0, Math.PI * 2);
              ctx.stroke();
              ctx.restore();

              // Cutout ashram hills at bottom when in forest_ashram mode
              if (kind === 'forest_ashram') {{
                drawStitchedPatch(() => {{
                  ctx.beginPath();
                  ctx.ellipse(W * 0.25, H * 0.90, W * 0.55, H * 0.20, 0, 0, Math.PI * 2);
                }}, '#16A34A');
                drawStitchedPatch(() => {{
                  ctx.beginPath();
                  ctx.ellipse(W * 0.80, H * 0.93, W * 0.52, H * 0.18, 0, 0, Math.PI * 2);
                }}, '#15803D');
              }}
            }}

            function drawChibiCutout(t) {{
              // Forest-ashram chibi paper-cutout placeholder (replace with episode character sheet)
              const bob = Math.sin(t * 3.2) * 10;
              const tilt = Math.sin(t * 1.8) * 0.035;
              ctx.save();
              ctx.translate(W / 2, H * 0.52 + bob);
              ctx.rotate(tilt);

              // Rounded stitched robe body
              drawStitchedPatch(() => {{
                ctx.beginPath();
                ctx.roundRect(-120, 20, 240, 230, 72);
              }}, '#EA580C');

              // Big round chibi head
              drawStitchedPatch(() => {{
                ctx.beginPath();
                ctx.arc(0, -110, 145, 0, Math.PI * 2);
              }}, '#F6C29F');

              // Cute stitched topknot / hair tuft
              drawStitchedPatch(() => {{
                ctx.beginPath();
                ctx.arc(0, -255, 48, 0, Math.PI * 2);
              }}, '#292524');

              // Tilak & huge expressive eyes
              ctx.fillStyle = '#DC2626';
              ctx.beginPath();
              ctx.ellipse(0, -168, 9, 24, 0, 0, Math.PI * 2);
              ctx.fill();

              for (const s of [-1, 1]) {{
                ctx.fillStyle = '#FFFFFF';
                ctx.beginPath();
                ctx.ellipse(s * 54, -108, 30, 36, 0, 0, Math.PI * 2);
                ctx.fill();
                ctx.fillStyle = '#1E1B4B';
                ctx.beginPath();
                ctx.arc(s * 54, -104, 17, 0, Math.PI * 2);
                ctx.fill();
                ctx.fillStyle = '#FFFFFF';
                ctx.beginPath();
                ctx.arc(s * 54 - 6, -112, 6, 0, Math.PI * 2);
                ctx.fill();
              }}

              // Expressive smile / surprise mouth
              ctx.strokeStyle = '#7C2D12';
              ctx.lineWidth = 7;
              ctx.lineCap = 'round';
              ctx.beginPath();
              ctx.arc(0, -52, 24, 0.15 * Math.PI, 0.85 * Math.PI);
              ctx.stroke();

              ctx.restore();
            }}

            function drawStitchedBanner(text, isRahasya, localT) {{
              if (!text) return;
              const p = Math.min(1, localT / 0.22);
              const pop = 0.88 + 0.12 * (1 + Math.sin(p * Math.PI) * 0.16);
              ctx.save();
              ctx.translate(W / 2, H * 0.13);
              ctx.scale(pop, pop);

              const bw = Math.min(W * 0.84, Math.max(480, text.length * 36 + 110));
              const bh = isRahasya ? 96 : 112;
              const fill = isRahasya ? '#312E81' : '#B91C1C';

              drawStitchedPatch(() => {{
                ctx.beginPath();
                ctx.roundRect(-bw / 2, -bh / 2, bw, bh, 24);
              }}, fill);

              ctx.fillStyle = isRahasya ? '#FDE047' : '#FFFDF5';
              ctx.font = `900 ${{isRahasya ? 48 : 54}}px "Poppins", "Baloo 2", sans-serif`;
              ctx.textAlign = 'center';
              ctx.textBaseline = 'middle';
              ctx.fillText(text, 0, 3);
              ctx.restore();
            }}

            function drawSourceBook(label) {{
              ctx.save();
              ctx.translate(W * 0.5, H * 0.235);
              drawStitchedPatch(() => {{
                ctx.beginPath();
                ctx.roundRect(-230, -34, 460, 68, 16);
              }}, '#FEF3C7', [8, 6]);
              ctx.fillStyle = '#7C2D12';
              ctx.font = '800 30px "Poppins", sans-serif';
              ctx.textAlign = 'center';
              ctx.textBaseline = 'middle';
              ctx.fillText('📖 ' + label, 0, 2);
              ctx.restore();
            }}

            window.renderAt = function renderAt(t) {{
              ctx.clearRect(0, 0, W, H);
              if (t < 3.0) {{
                drawBackdrop('saffron_sunburst', t);
                drawChibiCutout(t);
                drawStitchedBanner('{hook_banner}', false, t);
              }} else if (t < 6.5) {{
                drawBackdrop('forest_ashram', t);
                drawChibiCutout(t);
                drawStitchedBanner('SHURUAT KAHAN SE HUI?', false, t - 3.0);
                drawSourceBook('{source}');
              }} else if (t < 10.0) {{
                drawBackdrop('mystical_indigo', t);
                drawChibiCutout(t);
                drawStitchedBanner('GUDH RAHASYA', true, t - 6.5);
              }} else {{
                drawBackdrop('saffron_sunburst', t);
                drawChibiCutout(t);
                drawStitchedBanner('A YA B LIKH DO!', false, t - 10.0);
              }}
            }};

            let start = performance.now();
            function loop(now) {{
              if (!window.__MANUAL_STEP__) {{
                window.renderAt(((now - start) / 1000) % 14.0);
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

        # Assemble watermark-free Vedic Mysteries video + Hinglish karaoke ASS + -14 LUFS audio
        FRAMES_DIR="${{1:-frames}}"
        AUDIO_IN="${{2:-audio/mix.wav}}"
        OUT_MP4="${{3:-{slug}.mp4}}"

        python3 generate_karaoke_ass.py script.json karaoke.ass

        if [ ! -d "$FRAMES_DIR" ]; then
          echo "Error: frames directory '$FRAMES_DIR' not found." >&2
          echo "Render PNG frames (00001.png, ...) via Lemo-Opuscar core/render or Playwright first." >&2
          exit 1
        fi

        if [ -f "$AUDIO_IN" ]; then
          ffmpeg -y -framerate 30 -i "$FRAMES_DIR/%05d.png" -i "$AUDIO_IN" \\
            -vf "ass=karaoke.ass" \\
            -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium \\
            -af "loudnorm=I=-14:TP=-1.0:LRA=9" \\
            -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT_MP4"
        else
          ffmpeg -y -framerate 30 -i "$FRAMES_DIR/%05d.png" \\
            -vf "ass=karaoke.ass" \\
            -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium \\
            -movflags +faststart "$OUT_MP4"
        fi

        echo "Built watermark-free video: $OUT_MP4"
        """
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a Vedic Mysteries katha video project.")
    parser.add_argument("slug", help="Episode folder slug (e.g. garud-amrit)")
    parser.add_argument("--title", default="Garud Amrit Le Gaya", help="Story name")
    parser.add_argument("--hook-banner", default="AMRIT CHHEEN LIYA?!", help="Opening stitched banner (Hinglish CAPS)")
    parser.add_argument("--source", default="Mahabharata, Adi Parva", help="Named Hindu scripture source")
    parser.add_argument("--mode", choices=["short", "long"], default="short", help="short=9:16 (60-75s), long=16:9")
    parser.add_argument("--out", default=".", help="Parent directory for the episode")
    args = parser.parse_args()

    root = Path(args.out).resolve() / args.slug
    (root / "scene").mkdir(parents=True, exist_ok=True)
    (root / "audio").mkdir(parents=True, exist_ok=True)

    (root / "TREATMENT.md").write_text(
        build_treatment(args.title, args.slug, args.hook_banner, args.source, args.mode), encoding="utf-8"
    )
    (root / "script.json").write_text(
        json.dumps(build_script(args.title, args.hook_banner, args.source, args.mode), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    karaoke_py = root / "generate_karaoke_ass.py"
    karaoke_py.write_text(build_karaoke_script(), encoding="utf-8")
    karaoke_py.chmod(0o755)

    voice_py = root / "generate_voice.py"
    voice_py.write_text(build_voice_script(), encoding="utf-8")
    voice_py.chmod(0o755)

    (root / "scene" / "index.html").write_text(
        build_canvas_stage(args.title, args.hook_banner, args.source, args.mode), encoding="utf-8"
    )

    build_sh = root / "build.sh"
    build_sh.write_text(build_shell_script(args.slug), encoding="utf-8")
    build_sh.chmod(0o755)

    print(f"Scaffolded Vedic Mysteries episode at: {root}")


if __name__ == "__main__":
    main()
