#!/usr/bin/env bash
set -euo pipefail

# One-command macOS / Linux installer for Reel Producer Kit.
# Usage:
#   ./install.sh                    # Installs Antigravity plugin (default)
#   ./install.sh claude-global      # Installs into ~/.claude/skills/
#   ./install.sh antigravity-skills # Installs into ~/.gemini/config/skills/
#   ./install.sh project            # Installs into ./.claude/skills/

TARGET="${1:-antigravity-plugin}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$TARGET" in
  antigravity-plugin)
    DEST="$HOME/.gemini/config/plugins/reel-producer-kit"
    mkdir -p "$DEST"
    rsync -a --exclude='.git' --exclude='dist' --exclude='__pycache__' "$REPO_ROOT/" "$DEST/" 2>/dev/null || cp -R "$REPO_ROOT/." "$DEST/"
    echo "[+] Installed Antigravity Plugin -> $DEST"
    ;;
  antigravity-skills)
    DEST="$HOME/.gemini/config/skills"
    mkdir -p "$DEST"
    cp -R "$REPO_ROOT/skills/reel-producer" "$DEST/"
    cp -R "$REPO_ROOT/skills/ig-bilingual-seo" "$DEST/"
    cp -R "$REPO_ROOT/skills/ig-carousel-producer" "$DEST/"
    echo "[+] Installed Antigravity skills -> $DEST"
    ;;
  claude-global)
    DEST="$HOME/.claude/skills"
    mkdir -p "$DEST"
    cp -R "$REPO_ROOT/skills/reel-producer" "$DEST/"
    cp -R "$REPO_ROOT/skills/ig-bilingual-seo" "$DEST/"
    cp -R "$REPO_ROOT/skills/ig-carousel-producer" "$DEST/"
    echo "[+] Installed Claude Code global skills -> $DEST"
    ;;
  project)
    DEST="$(pwd)/.claude/skills"
    mkdir -p "$DEST"
    cp -R "$REPO_ROOT/skills/reel-producer" "$DEST/"
    cp -R "$REPO_ROOT/skills/ig-bilingual-seo" "$DEST/"
    cp -R "$REPO_ROOT/skills/ig-carousel-producer" "$DEST/"
    echo "[+] Installed project-local skills -> $DEST"
    ;;
  *)
    echo "Unknown target: $TARGET (use: antigravity-plugin | antigravity-skills | claude-global | project)"
    exit 1
    ;;
esac

echo "[*] Installing Python requirements..."
python3 -m pip install -q -r "$REPO_ROOT/requirements.txt" || true

echo ""
echo "[*] Running environment preflight check..."
python3 "$REPO_ROOT/skills/reel-producer/scripts/preflight_check.py"
