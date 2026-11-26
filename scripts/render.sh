#!/bin/bash
# beprepared: render a baseline pack HTML to an A4 PDF next to it, then check it.
# Usage: bash ~/.claude/skills/beprepared/scripts/render.sh path/to/Pack.html
# Needs python3 and a Chromium-based browser that can print headless. It looks, in order, for:
#   1. the binary in $CHROME, if set;
#   2. Playwright's headless shell (~/Library/Caches/ms-playwright on macOS, ~/.cache/ms-playwright on Linux);
#   3. Google Chrome or Chromium in /Applications (macOS);
#   4. chrome-headless-shell, chromium, chromium-browser, google-chrome or google-chrome-stable on PATH.
# The browser runs with a throwaway profile, so it never touches your own browser profile.
set -euo pipefail
IN="${1:-}"
if [ -z "$IN" ] || [ ! -f "$IN" ]; then echo "Usage: render.sh path/to/pack.html (file not found: ${IN:-none})"; exit 1; fi
DIR="$(cd "$(dirname "$IN")" && pwd)"
BASE="$(basename "$IN" .html)"
OUT="$DIR/$BASE.pdf"

find_chrome() {
  if [ -n "${CHROME:-}" ]; then echo "$CHROME"; return 0; fi
  local found="" c
  for c in "$HOME"/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell \
           "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell; do
    if [ -x "$c" ]; then found="$c"; fi
  done
  if [ -n "$found" ]; then echo "$found"; return 0; fi
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium"; do
    if [ -x "$c" ]; then echo "$c"; return 0; fi
  done
  for c in chrome-headless-shell chromium chromium-browser google-chrome google-chrome-stable; do
    if command -v "$c" >/dev/null 2>&1; then command -v "$c"; return 0; fi
  done
  return 1
}

CH="$(find_chrome)" || { echo "No Chrome or Chromium found. Install one (for example: npx playwright install chromium) or set CHROME=/path/to/chrome."; exit 1; }
[ -x "$CH" ] || { echo "Not an executable browser: $CH"; exit 1; }
PROFILE="$(mktemp -d)"
trap 'rm -rf "$PROFILE"' EXIT

"$CH" --headless --disable-gpu --no-first-run --user-data-dir="$PROFILE" \
  --no-pdf-header-footer --print-to-pdf-no-header --virtual-time-budget=4000 \
  --print-to-pdf="$OUT" "file://$DIR/$BASE.html" 2>&1 | tail -1

python3 -I - "$OUT" "$DIR/$BASE.html" <<'EOF'
import re, sys
pdf, html = sys.argv[1], sys.argv[2]
d = open(pdf, 'rb').read()
print('pages:', len(re.findall(rb'/Type\s*/Page[^s]', d)))
s = open(html, encoding='utf-8').read()
s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
text = re.sub(r'<[^>]+>', ' ', s)
print('em or en dashes:', len(re.findall('[\u2013\u2014]', text)), '(must be 0)')
print('exclamation marks:', text.count(chr(33)), '(must be 0)')
print('unfilled [brackets]:', len(re.findall(r'\[[A-Za-z][^\]]{0,60}\]', text)), '(must be 0 before sending)')
EOF
echo "PDF: $OUT"
