#!/bin/bash
# Wincraft v0.4.5 · Created 2026-11-29 by Damir Mustafic <mactech404@gmail.com> · MIT License
# Rebuilds ../../copilot/wincraft (the GitHub Copilot version) from plugins/wincraft.
# Run from anywhere:  bash extras/copilot/build.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
SRC="$ROOT/plugins/wincraft"
OUT="$ROOT/copilot/wincraft"
rm -rf "$OUT"; mkdir -p "$OUT/stages"
cp -R "$SRC/shared" "$OUT/shared"
cp -R "$SRC/skills/discovery/references" "$OUT/stages/references"
cp "$SRC/LICENSE" "$OUT/LICENSE"

# stage skills become plain instruction files (no front matter), loaded by the main skill
for s in discovery define setup context; do
  awk 'BEGIN{fm=0} NR==1&&$0=="---"{fm=1;next} fm==1&&$0=="---"{fm=2;next} fm==1{next} {print}' \
    "$SRC/skills/$s/SKILL.md" \
  | sed -e 's#\.\./\.\./shared/#../shared/#g' \
        -e 's#\.\./context/SKILL\.md#context.md#g' \
        -e 's#\.\./setup/SKILL\.md#setup.md#g' \
        -e 's#\.\./discovery/SKILL\.md#discovery.md#g' \
        -e 's#\.\./define/SKILL\.md#define.md#g' \
        -e "s#this skill's folder#the stages folder#g" \
        -e 's#the start stage#the main Wincraft skill#g' \
        -e 's#start skill#main Wincraft skill#g' \
        -e 's#the \([a-z]*\) skill#the \1 stage#g' \
  > "$OUT/stages/$s.md"
done

# main skill
sed -e 's#^name: start#name: wincraft#' \
    -e 's#\.\./\.\./shared/#shared/#g' \
    -e 's#\.\./context/SKILL\.md#stages/context.md#g' \
    -e 's#\.\./setup/SKILL\.md#stages/setup.md#g' \
    -e 's#\.\./discovery/SKILL\.md#stages/discovery.md#g' \
    -e 's#\.\./define/SKILL\.md#stages/define.md#g' \
    -e "s#this skill's folder#this skill's folder#g" \
    -e 's#the \*\*context\*\* skill#the **context** stage#g' \
    -e 's#the context skill#the context stage (stages/context.md)#g' \
    -e 's#the define skill#the define stage (stages/define.md)#g' \
    "$SRC/skills/start/SKILL.md" > "$OUT/SKILL.md"
# environments without a file system (e.g. a chat window): fall back to showing artifacts in the reply
sed -i.bak '/^Shared files/i\
**If you cannot create files here** (for example a chat-only window), show each artifact in the conversation instead, under its intended path as a heading, with the same content, and keep a short running list of the artifacts so far. Everything else works the same.\
' "$OUT/SKILL.md" && rm -f "$OUT/SKILL.md.bak"
sed -e 's#normal Claude Code engineering#normal engineering#' -e 's#start skill#main Wincraft skill#g' \
    "$SRC/skills/start/construct-operate.md" > "$OUT/construct-operate.md"
find "$OUT" -name .DS_Store -delete
echo "built $OUT"

# ChatGPT upload zip (plugin layout: skills/wincraft/SKILL.md at the archive root)
VER="$(grep -m1 -o '"version": *"[^"]*"' "$SRC/.claude-plugin/plugin.json" | sed 's/.*"\([^"]*\)"$/\1/')"
ST="$(mktemp -d)"; mkdir -p "$ST/skills"; cp -R "$OUT" "$ST/skills/wincraft"; cp "$ROOT/LICENSE" "$ST/LICENSE"
mkdir -p "$ROOT/../dist"; ZIP="$ROOT/../dist/wincraft-skill-chatgpt-$VER.zip"; rm -f "$ZIP"
(cd "$ST" && zip -qr "$ZIP" . -x '*.DS_Store'); rm -rf "$ST"
echo "zip $ZIP"
