#!/usr/bin/env python3
# Wincraft v0.4.17 · Created 2026-12-24 by Damir Mustafic <mactech404@gmail.com> · MIT License
"""Builds two things from GETTING-STARTED.md at the repo root:
  docs/index.html                                  the web page
  plugins/wincraft/shared/help/getting-started.md  the copy the help skill shows inside the chat
The plugin copy leaves out the install step and the install troubleshooting rows, because the plugin
text may not contain install steps. Run:  python3 extras/guide/build.py"""
import html, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / "GETTING-STARTED.md").read_text()

# ---------- plugin copy ----------
body = re.sub(r"<!--.*?-->\n?", "", SRC, flags=re.S)
m = re.search(r"^## Step 1\. Install.*?^---\n", body, flags=re.S | re.M)
body = body[:m.start()] + body[m.end():]
def renum(mo):
    n = int(mo.group(1)); return f"## Step {n-1}."
body = re.sub(r"^## Step (\d+)\.", lambda mo: renum(mo) if int(mo.group(1)) >= 2 else mo.group(0), body, flags=re.M)
body = body.replace("**What you need.** A project folder, and an AI tool that can run Wincraft (Claude Code, the ChatGPT app, Codex, or GitHub Copilot). Everything else is optional, and each optional item is explained in step 2.",
                    "**What you need.** A project folder. Everything else is optional, and each optional item is explained in step 1.")
body = body.replace("Follow the steps in order.", "Follow the steps in order.")
body = re.sub(r"^\| \"marketplace root does not contain[^\n]*\n", "", body, flags=re.M)
body = re.sub(r"^\| Nothing happens when you say[^\n]*\n", "", body, flags=re.M)
body = body.replace("In Claude Code you can also run `/wincraft:start`.", "")
body = body.replace("step 2", "step 1")
body = re.sub(r"\n\nFound a bug or have a question\?.*$", "\n", body, flags=re.S)
out = ROOT / "plugins/wincraft/shared/help/getting-started.md"
out.write_text("<!-- Wincraft v0.4.17 · Generated from GETTING-STARTED.md by extras/guide/build.py. Do not edit by hand. -->\n" + body.strip() + "\n")
bad = re.findall(r"(?i)\binstall\w*|npm|@wincraft|\$wincraft|/plugin|/wincraft|https?://", out.read_text())
if bad: sys.exit(f"plugin copy still has banned text: {sorted(set(bad))}")

# ---------- html page ----------
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t
def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
lines = re.sub(r"<!--.*?-->\n?", "", SRC, flags=re.S).splitlines()
parts, i, toc = [], 0, []
while i < len(lines):
    l = lines[i]
    if l.startswith("```"):
        j = i + 1; buf = []
        while not lines[j].startswith("```"): buf.append(lines[j]); j += 1
        parts.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>"); i = j + 1; continue
    if l.strip() == "---": parts.append("<hr>"); i += 1; continue
    mh = re.match(r"^(#{1,3}) (.*)", l)
    if mh:
        n = len(mh.group(1)); t = mh.group(2)
        if n == 2: toc.append((slug(t), t))
        parts.append(f'<h{n} id="{slug(t)}">{inline(t)}</h{n}>'); i += 1; continue
    if l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"): rows.append(lines[i]); i += 1
        cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
        head = cells(rows[0]); data = [cells(r) for r in rows[2:]]
        parts.append("<div class='tw'><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>" +
                     "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in data) + "</tbody></table></div>"); continue
    if re.match(r"^(- |\d+\. )", l):
        ordered = bool(re.match(r"^\d+\. ", l)); items = []
        while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
            items.append(re.sub(r"^(- |\d+\. )", "", lines[i])); i += 1
        tag = "ol" if ordered else "ul"
        parts.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>"); continue
    if l.startswith("> "): parts.append(f"<blockquote>{inline(l[2:])}</blockquote>"); i += 1; continue
    if l.strip() == "": i += 1; continue
    buf = [l]; i += 1
    while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||```|- |\d+\. |> |---)", lines[i]): buf.append(lines[i]); i += 1
    parts.append(f"<p>{inline(' '.join(buf))}</p>")
nav = "".join(f'<a href="#{s}">{html.escape(t, quote=False)}</a>' for s, t in toc)
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Getting started with Wincraft</title>
<style>
:root{{--ink:#1c1b19;--mute:#5d5a52;--line:#e4e0d6;--bg:#fbfaf6;--acc:#a8741a;--code:#f2efe6}}
@media(prefers-color-scheme:dark){{:root{{--ink:#ece9df;--mute:#a7a396;--line:#37352f;--bg:#1a1916;--acc:#e0a53c;--code:#26241f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,Segoe UI,sans-serif}}
.wrap{{display:grid;grid-template-columns:220px minmax(0,760px);gap:48px;max-width:1080px;margin:0 auto;padding:32px 20px 80px}}
nav{{position:sticky;top:24px;align-self:start;display:flex;flex-direction:column;gap:6px;font-size:14px}}
nav a{{color:var(--mute);text-decoration:none;padding:3px 0}}nav a:hover{{color:var(--acc)}}
h1{{font-size:2rem;line-height:1.2;margin:0 0 12px}}h2{{font-size:1.4rem;margin:2.2em 0 .5em;scroll-margin-top:16px}}h3{{font-size:1.1rem;margin:1.6em 0 .4em}}
a{{color:var(--acc)}}hr{{border:0;border-top:1px solid var(--line);margin:2em 0}}
code{{background:var(--code);padding:.1em .35em;border-radius:4px;font-size:.9em}}
pre{{background:var(--code);padding:14px 16px;border-radius:8px;overflow:auto}}pre code{{background:none;padding:0}}
.tw{{overflow-x:auto;margin:1em 0}}table{{border-collapse:collapse;width:100%;font-size:.95rem}}
th,td{{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}}th{{background:var(--code)}}
blockquote{{margin:1em 0;padding:.4em 1em;border-left:3px solid var(--acc);color:var(--mute)}}
@media(max-width:820px){{.wrap{{grid-template-columns:1fr}}nav{{position:static;flex-direction:row;flex-wrap:wrap;gap:4px 14px}}}}
</style></head><body><div class="wrap"><nav>{nav}</nav><main>{"".join(parts)}</main></div></body></html>"""
(ROOT / "docs/index.html").write_text(page)
print("wrote docs/index.html and plugins/wincraft/shared/help/getting-started.md")
