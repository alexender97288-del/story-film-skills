#!/usr/bin/env bash
set -euo pipefail

# Install story-film-skills into Antigravity, Claude Code, and/or Lemo-Opuscar (~/lemo-my-styles).
# Usage:
#   ./scripts/install.sh              # installs to all detected targets (Antigravity, Claude, Lemo-Opuscar)
#   ./scripts/install.sh --antigravity
#   ./scripts/install.sh --claude
#   ./scripts/install.sh --lemo

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS=("zack-3d-narrative" "pothi-myth-short" "vedic-mysteries-katha" "epic-myth-chronicle")

DO_AGY=0
DO_CLAUDE=0
DO_LEMO=0

if [ "$#" -eq 0 ]; then
  DO_AGY=1
  DO_CLAUDE=1
  DO_LEMO=1
else
  for arg in "$@"; do
    case "$arg" in
      --antigravity) DO_AGY=1 ;;
      --claude) DO_CLAUDE=1 ;;
      --lemo) DO_LEMO=1 ;;
      *)
        echo "Unknown option: $arg" >&2
        echo "Usage: $0 [--antigravity] [--claude] [--lemo]" >&2
        exit 1
        ;;
    esac
  done
fi

if [ "$DO_AGY" -eq 1 ]; then
  AGY_DIR="${HOME}/.gemini/config/skills"
  mkdir -p "$AGY_DIR"
  for s in "${SKILLS[@]}"; do
    rm -rf "${AGY_DIR}/${s}"
    cp -R "${REPO_ROOT}/skills/${s}" "${AGY_DIR}/${s}"
    echo "[Antigravity] Installed ${s} -> ${AGY_DIR}/${s}"
  done
fi

if [ "$DO_CLAUDE" -eq 1 ]; then
  CLAUDE_DIR="${HOME}/.claude/skills"
  mkdir -p "$CLAUDE_DIR"
  for s in "${SKILLS[@]}"; do
    rm -rf "${CLAUDE_DIR}/${s}"
    cp -R "${REPO_ROOT}/skills/${s}" "${CLAUDE_DIR}/${s}"
    echo "[Claude Code] Installed ${s} -> ${CLAUDE_DIR}/${s}"
  done
fi

if [ "$DO_LEMO" -eq 1 ]; then
  LEMO_DIR="${HOME}/lemo-my-styles"
  README="${LEMO_DIR}/README.md"
  mkdir -p "$LEMO_DIR"

  if [ ! -f "$README" ]; then
    cat > "$README" <<'EOF'
# My Styles

| English | Chinese | Slug | Base | Description |
|---|---|---|---|---|
EOF
  fi

  for s in "${SKILLS[@]}"; do
    TARGET="${LEMO_DIR}/${s}"
    mkdir -p "$TARGET"
    cp "${REPO_ROOT}/skills/${s}/references/STYLE.md" "${TARGET}/STYLE.md"
    cp "${REPO_ROOT}/skills/${s}/references/style.json" "${TARGET}/style.json"

    if ! grep -q "| \`${s}\` |" "$README"; then
      if [ "$s" = "zack-3d-narrative" ]; then
        echo "| Zack 3D Narrative | 3D 叙事短片 | \`zack-3d-narrative\` | \`lowpoly-island\` | Stylized-realistic 3D CGI narrative cinema with warm-vs-cool lighting, tight close-ups, and twist storytelling. |" >> "$README"
      elif [ "$s" = "pothi-myth-short" ]; then
        echo "| Pothi Myth Short | 神话竖屏手绘短片 | \`pothi-myth-short\` | \`midcentury-toon\` | Vertical 9:16 bold-outlined 2D cartoon mythological Short with crimson-gold sunburst, ornate border, silhouette slashes, and two-tone captions. |" >> "$README"
      elif [ "$s" = "vedic-mysteries-katha" ]; then
        echo "| Vedic Mysteries Cutout | 吠陀神话拼布剪纸 | \`vedic-mysteries-katha\` | \`comic-history\` | Flat 2D paper-cutout stitched-patchwork chibi Hindi katha with dashed white stitches, stitched Hinglish top banners, GUDH RAHASYA beats, and word-by-word karaoke subtitles. |" >> "$README"
      elif [ "$s" = "epic-myth-chronicle" ]; then
        echo "| Epic Myth Chronicle | 史诗神话纪事短片 | \`epic-myth-chronicle\` | \`midcentury-toon\` | Vertical 9:16 stylized 2D vector mythological chronicle with paper grain, 3-tier yellow/white hook titles, parting-cloud vector maps, and 1-2 word alternating captions. |" >> "$README"
      fi
    fi
    echo "[Lemo-Opuscar] Registered ${s} -> ${TARGET}"
  done
fi

echo "Done."
