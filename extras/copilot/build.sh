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
for s in discovery define setup context help; do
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
    -e 's#\.\./help/SKILL\.md#stages/help.md#g' \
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
# The same layout is kept in chatgpt/wincraft, which .agents/plugins/marketplace.json points to.
ST="$ROOT/chatgpt/wincraft"; rm -rf "$ST"; mkdir -p "$ST/skills"; cp -R "$OUT" "$ST/skills/wincraft"; cp "$ROOT/LICENSE" "$ST/LICENSE"
# manifest + icons so ChatGPT shows name, version, links and the icon
mkdir -p "$ST/.codex-plugin" "$ST/assets" "$ST/skills/wincraft/agents" "$ST/skills/wincraft/assets"
cp "$SRC/.claude-plugin/icon.png" "$ST/assets/icon.png"; cp "$SRC/.claude-plugin/icon.png" "$ST/assets/logo.png"
cp "$SRC/.claude-plugin/icon.png" "$ST/skills/wincraft/assets/icon.png"
cat > "$ST/.codex-plugin/plugin.json" <<JSON
{
  "name": "wincraft",
  "version": "$VER",
  "description": "A lean product development workflow: validate an idea with real evidence, define it, build it, and check the results. You decide at four gates.",
  "author": { "name": "Damir Mustafic", "url": "https://github.com/mactech404" },
  "homepage": "https://github.com/mactech404/wincraft",
  "repository": "https://github.com/mactech404/wincraft",
  "license": "MIT",
  "keywords": ["product management", "discovery", "prd", "workflow"],
  "skills": "./skills/",
  "interface": {
    "displayName": "Wincraft",
    "shortDescription": "Lean product workflow",
    "longDescription": "Takes a product idea from discovery through requirements to build and results. It researches with cited sources, rates its own confidence, sizes the work, and stops at four gates where you decide. Craft builds it. Art knows when to stop.",
    "developerName": "Damir Mustafic",
    "category": "Productivity",
    "capabilities": ["Interactive", "Write"],
    "websiteURL": "https://github.com/mactech404/wincraft",
    "defaultPrompt": ["I have an idea for a new feature. Help me validate it.", "Where do my initiatives stand?"],
    "brandColor": "#F6C650",
    "composerIcon": "./assets/icon.png",
    "logo": "./assets/logo.png"
  }
}
JSON
cat > "$ST/skills/wincraft/agents/openai.yaml" <<YAML
interface:
  display_name: "Wincraft"
  short_description: "Lean product workflow, from idea to results"
  icon_small: "./assets/icon.png"
  icon_large: "./assets/icon.png"
  brand_color: "#F6C650"
YAML
mkdir -p "$ROOT/../dist"; ZIP="$ROOT/../dist/wincraft-skill-chatgpt-$VER.zip"; rm -f "$ZIP"
(cd "$ST" && zip -qr "$ZIP" . -x '*.DS_Store')
echo "zip $ZIP"
