#!/usr/bin/env python3
# Wincraft v0.4.19 · Created 2026-12-24 by Damir Mustafic <mactech404@gmail.com> · MIT License
"""Builds three things from GETTING-STARTED.md at the repo root (the one file to edit):
  README.md                                        the front page of the GitHub repository
  docs/index.html                                  the web page
  plugins/wincraft/shared/help/getting-started.md  the copy the help skill shows inside the chat
The plugin copy leaves out the install step and the install troubleshooting rows, because the plugin
text may not contain install steps. Run:  python3 extras/guide/build.py"""
import html, os, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / "GETTING-STARTED.md").read_text()

import json, subprocess
VERSION = json.loads((ROOT / "plugins/wincraft/.claude-plugin/plugin.json").read_text())["version"]
try:
    COMMIT = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True).strip()
except Exception:
    COMMIT = ""
REPO = "https://github.com/mactech404/wincraft"
# ---------- repository front page ----------
_readme_body = re.sub(r"<!--.*?-->\n?", "", SRC, flags=re.S).strip()
_banner = ("> **Wincraft v" + VERSION + "** · [Web version with search](https://mactech404.github.io/wincraft/) · "
           "[Full reference](REFERENCE.md) · [Releases](" + REPO + "/releases) · MIT license\n")
(ROOT / "README.md").write_text("<!-- Wincraft v" + VERSION + " · Generated from GETTING-STARTED.md by extras/guide/build.py. Do not edit by hand: edit GETTING-STARTED.md and run the build. -->\n"
    + _banner + "\n" + _readme_body + "\n")
# ---------- plugin copy ----------
body = re.sub(r"<!--.*?-->\n?", "", SRC, flags=re.S)
m = re.search(r"^## Step 1\. Install.*?^---\n", body, flags=re.S | re.M)
body = body[:m.start()] + body[m.end():]
def renum(mo):
    n = int(mo.group(1)); return f"## Step {n-1}."
body = re.sub(r"^## Step (\d+)\.", lambda mo: renum(mo) if int(mo.group(1)) >= 2 else mo.group(0), body, flags=re.M)
body = body.replace("You need a project folder and an AI tool that can run Wincraft, such as Claude Code, the ChatGPT app, Codex, or GitHub Copilot. Other setup is optional and explained in step 2.",
                    "You need a project folder. Other setup is optional and explained in step 1.")
body = body.replace("Follow the steps in order.", "Follow the steps in order.")
body = re.sub(r"^\| \"marketplace root does not contain[^\n]*\n", "", body, flags=re.M)
body = re.sub(r"^\| Nothing happens when you say[^\n]*\n", "", body, flags=re.M)
body = body.replace("In Claude Code you can also run `/wincraft:start`.", "")
body = body.replace("**Then start Wincraft in that folder:** type `@wincraft` in ChatGPT, `$wincraft` in Codex, or `/wincraft:start` in Claude Code. In Claude and GitHub Copilot you can also just say what you want to build. The first time it runs, Wincraft creates a `product/` folder, and all of its files go there.",
                    "**The first time Wincraft runs in it, it creates a `product/` folder, and all of its files go there.**")
body = body.replace("step 2", "step 1")
def _quote_fences(mo):
    return "\n".join(("> " + l).rstrip() for l in mo.group(1).split("\n")) + "\n"
body = re.sub(r"^```[^\n]*\n(.*?)^```\n", _quote_fences, body, flags=re.S | re.M)
body = body.replace("| `product/config.yaml` |", "| The settings file in `product/` |").replace("`product/config.yaml`", "the settings file in `product/`")
body = re.sub(r"\n\nFound a bug or have a question\?.*$", "\n", body, flags=re.S)
out = ROOT / "plugins/wincraft/shared/help/getting-started.md"
out.write_text(f"<!-- Wincraft v{VERSION} · Generated from GETTING-STARTED.md by extras/guide/build.py. Do not edit by hand. -->\n" + body.strip() + "\n")
bad = re.findall(r"(?i)\binstall\w*|npm|@wincraft|\$wincraft|/plugin|/wincraft|https?://|```|config\.ya?ml|github\.io", out.read_text())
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
        if n == 2 and (toc or t.startswith("Step 1.")): toc.append((slug(t), t))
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
if len(parts) > 3 and parts[0].startswith("<h1"):
    parts[0:3] = ['<section class="hero">' + "".join(parts[0:3]) + "</section>"]
def _icon(name):
    svg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", name + ".svg")).read()
    inner = re.sub(r'<path stroke="none"[^>]*/>', "", re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1))
    inner = re.sub(r"\s+", " ", inner).strip()
    return ('<svg class="ti" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + inner + "</svg>")
def _tabs(parts):
    try:
        a = next(k for k, x in enumerate(parts) if x.startswith("<h2") and "Step 1. Install" in x)
    except StopIteration:
        return parts
    b = next(k for k in range(a + 1, len(parts)) if parts[k] == "<hr>")
    body = parts[a + 1:b]
    groups = {"claude": [], "chatgpt": [], "copilot": []}; intro = []; after = []; cur = None
    for x in body:
        if x.startswith("<h3"):
            t = re.sub(r"<[^>]+>", "", x).lower()
            cur = "claude" if t.startswith("claude") else "chatgpt" if ("chatgpt" in t or "codex" in t) else "copilot" if "copilot" in t else None
        if x.startswith("<p><strong>Check it worked"): cur = "after"
        if cur is None: intro.append(x)
        elif cur == "after": after.append(x)
        else: groups[cur].append(x)
    if not all(groups.values()): return parts
    meta = [("claude", "Claude / Code", "brand-claude"), ("chatgpt", "ChatGPT / Codex", "brand-openai"), ("copilot", "GitHub Copilot", "brand-github-copilot")]
    bar = "".join(f'<button type="button" role="tab" class="tab" id="tab-{k}" data-tab="{k}" aria-controls="panel-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{_icon(ic)}<span>{lab}</span></button>' for i, (k, lab, ic) in enumerate(meta))
    panels = "".join(f'<div class="panel{" on" if i == 0 else ""}" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}" data-tab="{k}">' + "".join(groups[k]) + "</div>" for i, (k, lab, ic) in enumerate(meta))
    block = f'<div class="tabs"><div class="tablist" role="tablist" aria-label="Choose your tool">{bar}</div>{panels}</div>'
    return parts[:a + 1] + intro + [block] + after + parts[b:]
parts = _tabs(parts)
def _short(t):
    return re.split(r"\s*[:(]", re.sub(r"^Step \d+\.\s*", "", t))[0].strip()
def _item(sl, t):
    m = re.match(r"^Step (\d+)\.", t); lab = html.escape(_short(t), quote=False); ttl = html.escape(t, quote=True)
    if m:
        return (f'<li><a href="#{sl}" title="{ttl}">'
                f'<span class="dot">{m.group(1)}</span><span class="what">{lab}</span></a></li>')
    return (f'<li><a href="#{sl}" title="{ttl}" class="plain">'
            f'<span class="dot small"></span><span class="what">{lab}</span></a></li>')
nav = "".join(_item(sl, t) for sl, t in toc)
CSS = r"""
:root{--bg:oklch(1 0 0);--page-tint:oklch(1 0 0);--fg:oklch(0.148 0.004 228.8);--card:oklch(1 0 0);--primary:oklch(0.488 0.243 264.376);--primary-fg:oklch(0.97 0.014 254.604);--brand:oklch(0.488 0.243 264.376);--muted:oklch(0.963 0.002 197.1);--muted-fg:oklch(0.56 0.021 213.5);--border:oklch(0.925 0.005 214.3);--glow-cyan:oklch(0.72 0.14 215);--glow-violet:oklch(0.62 0.2 295);--glass-bg:oklch(1 0 0 / .62);--shadow-glass:inset 0 1px 0 rgba(255,255,255,.7),inset 0 -1px 0 oklch(0.148 0.004 228.8 / .04),0 10px 40px -12px oklch(0.148 0.004 228.8 / .22);--shadow-liquid:inset 1px 1px 12px -4px rgba(255,255,255,.9),0 30px 70px -20px oklch(0.3 0.12 265 / .4);--shadow-btn:inset 0 1px 0 rgba(255,255,255,.28),0 6px 18px -6px oklch(0.488 0.243 264.376);--r:0.625rem;--r-xl:0.875rem;--r-3xl:1.375rem}
@media(prefers-color-scheme:dark){:root{--bg:oklch(0.148 0.004 228.8);--page-tint:oklch(0.23 0.095 265);--fg:oklch(0.987 0.002 197.1);--card:oklch(0.218 0.008 223.9);--primary:oklch(0.424 0.199 265.638);--brand:oklch(0.623 0.214 259.815);--muted:oklch(0.275 0.011 216.9);--muted-fg:oklch(0.723 0.014 214.4);--border:oklch(1 0 0 / .1);--glass-bg:oklch(0.218 0.008 223.9 / .55);--shadow-glass:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(0,0,0,.3),0 12px 40px -12px rgba(0,0,0,.55);--shadow-liquid:inset 1px 1px 14px -6px rgba(255,255,255,.25),0 30px 80px -20px rgba(0,0,0,.7);--shadow-btn:inset 0 1px 0 rgba(255,255,255,.28),0 6px 18px -6px oklch(0.424 0.199 265.638)}}
*{box-sizing:border-box}
html{background:var(--page-tint);color-scheme:light dark}
body{margin:0;color:var(--fg);font:400 1.125rem/1.8 Raleway,system-ui,sans-serif;min-height:100vh;
background:radial-gradient(60rem 36rem at 12% -8%,oklch(0.72 0.14 215 / .16),transparent 70%),radial-gradient(52rem 34rem at 92% 4%,oklch(0.62 0.2 295 / .16),transparent 70%),var(--page-tint);background-attachment:fixed}
@media(prefers-color-scheme:dark){body{background:radial-gradient(60rem 36rem at 12% -8%,oklch(0.72 0.14 215 / .2),transparent 70%),radial-gradient(52rem 34rem at 92% 4%,oklch(0.62 0.2 295 / .2),transparent 70%),var(--page-tint);background-attachment:fixed}}
.glass{background:var(--glass-bg);-webkit-backdrop-filter:blur(18px) saturate(1.4);backdrop-filter:blur(18px) saturate(1.4);border:1px solid var(--border);box-shadow:var(--shadow-glass)}
.liquid-glass{background:var(--glass-bg);-webkit-backdrop-filter:blur(26px) saturate(1.6);backdrop-filter:blur(26px) saturate(1.6);border:1px solid var(--border);box-shadow:var(--shadow-liquid)}
.wrap{display:grid;grid-template-columns:250px minmax(0,780px);gap:40px;max-width:1100px;margin:0 auto;padding:28px 20px 96px}
nav{position:sticky;top:20px;align-self:start;display:flex;flex-direction:column;gap:2px;padding:14px;border-radius:var(--r-xl);font:500 .9rem/1.4 Raleway,sans-serif}
nav .brand{display:flex;align-items:center;gap:10px;font:600 1rem/1.2 "Space Grotesk",sans-serif;margin:2px 6px 10px;color:var(--fg)}
.logo{display:block;border-radius:22%;box-shadow:0 6px 18px -8px rgba(0,0,0,.5)}nav .logo{width:34px;height:34px}
nav a{color:var(--muted-fg);text-decoration:none;padding:6px 8px;border-radius:var(--r)}nav a:hover{color:var(--fg);background:var(--muted)}
main h1,main h2,main h3{font-family:"Space Grotesk",sans-serif;letter-spacing:-.01em;line-height:1.2}
main h1{font-size:clamp(2rem,5vw,2.9rem);margin:0 0 .5em}
main h2{font-size:1.65rem;margin:2.4em 0 .6em;scroll-margin-top:16px}main h3{font-size:1.2rem;margin:1.8em 0 .5em}
.hero{padding:8px 0 0;margin-bottom:8px}.hero p:last-child{margin-bottom:0}
a{color:var(--brand)}a:hover{text-decoration:underline}
hr{border:0;border-top:1px solid var(--border);margin:2.4em 0}
code{font-family:"Geist Mono",ui-monospace,monospace;background:var(--muted);padding:.12em .4em;border-radius:6px;font-size:.88em}
pre{background:var(--muted);padding:16px 18px;border-radius:var(--r-xl);overflow:auto;border:1px solid var(--border)}pre code{background:none;padding:0;font-size:.9rem;line-height:1.6}
.tw{overflow-x:auto;margin:1.2em 0;border-radius:var(--r-xl)}
table{border-collapse:separate;border-spacing:0;width:100%;font-size:1rem;line-height:1.6}
th,td{padding:10px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--border)}
th{font:600 .85rem "Space Grotesk",sans-serif;color:var(--muted-fg);text-transform:uppercase;letter-spacing:.04em}tr:last-child td{border-bottom:0}
blockquote{margin:1.2em 0;padding:.5em 1.1em;border-left:3px solid var(--brand);color:var(--muted-fg)}
strong{font-weight:600}
li{margin:.25em 0}
.cta{display:inline-block;margin-top:6px;padding:10px 18px;border-radius:999px;background:var(--primary);color:var(--primary-fg);text-decoration:none;font-weight:600;box-shadow:var(--shadow-btn)}
.cta:hover{text-decoration:none;filter:brightness(1.08)}
.menu summary{display:none;cursor:pointer;list-style:none;font:600 .95rem "Space Grotesk",sans-serif;padding:8px;border-radius:var(--r)}
.menu summary::-webkit-details-marker{display:none}
.tl{list-style:none;margin:6px 0 0;padding:0}
.tl li{position:relative;margin:0}
.tl li::before{content:"";position:absolute;left:12px;top:0;bottom:0;width:2px;background:color-mix(in oklab,var(--muted-fg) 38%,transparent)}
.tl li.first::before{top:50%}.tl li.last::before{bottom:50%}
.tl a{position:relative;display:grid;grid-template-columns:26px minmax(0,1fr);column-gap:12px;align-items:center;padding:9px 0;border-radius:0;color:var(--fg);text-decoration:none;font:500 .92rem/1.35 Raleway,sans-serif}
.tl a:hover{background:none;color:var(--brand)}
.tl .dot{position:relative;z-index:1;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:var(--primary);color:var(--primary-fg);font:600 .8rem "Space Grotesk",sans-serif;box-shadow:var(--shadow-btn)}
.tl .dot.small{width:12px;height:12px;margin:7px;background:var(--muted-fg);opacity:.55;box-shadow:none}
.tl .plain .what{color:var(--muted-fg)}
.tl a:hover .what{color:var(--brand)}
.tl a[aria-current="true"] .dot{box-shadow:0 0 0 4px oklch(0.623 0.214 259.815 / .32),var(--shadow-btn)}
.tl a[aria-current="true"] .dot.small{opacity:1;background:var(--brand);box-shadow:0 0 0 4px oklch(0.623 0.214 259.815 / .32)}
.tl a[aria-current="true"] .what{font-weight:600;color:var(--fg)}
.tabs{border:1px solid var(--border);border-radius:var(--r-xl);background:var(--glass-bg);box-shadow:var(--shadow-glass);overflow:hidden;margin:18px 0 8px}
.tablist{display:flex;border-bottom:1px solid var(--border);background:color-mix(in oklab,var(--muted) 55%,transparent)}
.tab{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:9px;padding:15px 12px 13px;border:0;border-bottom:3px solid transparent;border-radius:0;background:transparent;color:var(--muted-fg);font:600 .95rem "Space Grotesk",sans-serif;cursor:pointer;transition:color .15s,background-color .15s}
.tab+.tab{border-left:1px solid var(--border)}
.tab:hover{color:var(--fg);background:color-mix(in oklab,var(--fg) 6%,transparent)}
.tab[aria-selected="true"]{color:var(--fg);background:oklch(0.623 0.214 259.815 / .14);border-bottom-color:var(--brand)}
.tab:focus-visible{outline-offset:-4px}
.tab .ti{flex:none}
.panel{display:none;padding:6px 26px 14px}.panel.on,.tabs.all .panel{display:block}
.panel>:first-child{margin-top:1.2em}
.tabs.all .tablist{display:none}
.tabs.all .panel+.panel{border-top:1px solid var(--border)}
.ver{margin:12px 4px 2px;padding-top:12px;border-top:1px solid var(--border);font-size:.8rem;color:var(--muted-fg);display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.ver a{color:var(--muted-fg);text-decoration:none}.ver a:hover{color:var(--brand);text-decoration:underline}
.by{display:flex;align-items:center;gap:10px;margin:10px 4px 2px;font-size:.8rem;color:var(--muted-fg);text-decoration:none}
.by:hover{color:var(--brand)}
.by img{width:28px;height:28px;border-radius:50%;object-fit:cover;border:1px solid var(--border)}
.ver .sha{font-family:"Geist Mono",ui-monospace,monospace}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.content{min-width:0}
.search{position:sticky;top:16px;z-index:5;display:flex;align-items:center;gap:14px;padding:6px 8px 6px 22px;border-radius:999px;margin-bottom:22px}
.search input{flex:1;min-width:0;padding:12px 0;border:0;outline:0;background:transparent;color:var(--fg);font:500 1rem Raleway,sans-serif}
.search input::placeholder{color:var(--muted-fg)}
.search:focus-within{box-shadow:var(--shadow-liquid),0 0 0 2px oklch(0.623 0.214 259.815 / .55)}
#count{font-size:.85rem;color:var(--muted-fg);white-space:nowrap;padding-right:14px}
#count:empty{display:none}
mark{background:oklch(0.623 0.214 259.815 / .3);color:inherit;border-radius:4px;padding:0 .12em}
[hidden]{display:none!important}
a:focus-visible,button:focus-visible,input:focus-visible{outline:2px solid var(--brand);outline-offset:2px}
.search input:focus-visible{outline:0}
.wrap>*{min-width:0}main{overflow-wrap:break-word}td,th{overflow-wrap:normal;word-break:normal}
@media(max-width:860px){.wrap{grid-template-columns:minmax(0,1fr);gap:20px;padding-top:16px}nav{position:static;border-radius:var(--r-3xl)}.menu summary{display:block}.tab{flex-direction:column;gap:5px;font-size:.8rem;padding:12px 4px 10px}.panel{padding:4px 16px 10px}}
@media(prefers-reduced-motion:no-preference){a,.cta{transition:color .15s,background-color .15s,filter .15s}}
"""
JS = r"""
(function(){
var q=document.getElementById("q"),count=document.getElementById("count"),main=document.querySelector("main");
var els=Array.prototype.slice.call(main.children);
els.forEach(function(e){e.setAttribute("data-orig",e.innerHTML)});
var navLinks=Array.prototype.slice.call(document.querySelectorAll(".tl a"));
var menu=document.getElementById("menu"),mq=window.matchMedia("(max-width:860px)");
menu.open=!mq.matches;mq.addEventListener("change",function(e){menu.open=!e.matches});
var heads=Array.prototype.slice.call(main.querySelectorAll("h2")),ticking=false;
function spy(){
  ticking=false;var cur=null;
  heads.forEach(function(h){if(!h.hidden&&h.getBoundingClientRect().top<=140)cur=h.id});
  if(!cur){var f=heads.filter(function(h){return !h.hidden})[0];cur=f?f.id:null}
  navLinks.forEach(function(a){if(a.getAttribute("href")==="#"+cur)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});
}
window.addEventListener("scroll",function(){if(!ticking){ticking=true;requestAnimationFrame(spy)}},{passive:true});
function words(v){return v.toLowerCase().split(/\s+/).filter(Boolean)}
function has(e,w){var t=e.textContent.toLowerCase();return w.every(function(x){return t.indexOf(x)>-1})}
function esc(x){return x.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")}
function mark(e,w){
  var re=new RegExp("("+w.map(esc).join("|")+")","gi"),tw=document.createTreeWalker(e,NodeFilter.SHOW_TEXT),nodes=[],n;
  while((n=tw.nextNode()))nodes.push(n);
  nodes.forEach(function(t){
    if(!re.test(t.nodeValue)){re.lastIndex=0;return}
    re.lastIndex=0;
    var span=document.createElement("span");
    span.innerHTML=t.nodeValue.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(re,"<mark>$1</mark>");
    t.parentNode.replaceChild(span,t);
  });
}
function ends(){
  var v=Array.prototype.slice.call(document.querySelectorAll(".tl li")).filter(function(l){return !l.hidden});
  document.querySelectorAll(".tl li").forEach(function(l){l.classList.remove("first","last")});
  if(v.length){v[0].classList.add("first");v[v.length-1].classList.add("last")}
}
var activeTab="claude";
function applyTabs(){
  document.querySelectorAll(".tabs").forEach(function(t){
    t.querySelectorAll(".tab").forEach(function(b){var on=b.getAttribute("data-tab")===activeTab;b.setAttribute("aria-selected",on?"true":"false");b.tabIndex=on?0:-1});
    t.querySelectorAll(".panel").forEach(function(p){p.classList.toggle("on",p.getAttribute("data-tab")===activeTab)});
  });
}
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".tab");if(b){activeTab=b.getAttribute("data-tab");applyTabs()}});
document.addEventListener("keydown",function(e){
  var b=e.target.closest&&e.target.closest(".tab");if(!b||(e.key!=="ArrowRight"&&e.key!=="ArrowLeft"))return;
  var all=Array.prototype.slice.call(b.parentNode.querySelectorAll(".tab")),i=all.indexOf(b)+(e.key==="ArrowRight"?1:-1);
  var n=all[(i+all.length)%all.length];activeTab=n.getAttribute("data-tab");applyTabs();n.focus();e.preventDefault();
});
function run(){
  var w=words(q.value);
  els.forEach(function(e){e.innerHTML=e.getAttribute("data-orig");e.hidden=false;if(e.classList.contains("tabs"))e.classList.toggle("all",words(q.value).length>0)});applyTabs();
  navLinks.forEach(function(a){a.parentNode.hidden=false});
  if(!w.length){count.textContent="";ends();spy();return}
  var vis=els.map(function(){return false}),unitStart=0,unitHead=-1,matches=0;
  function isHead(e){return e.tagName==="H2"||e.tagName==="H3"}
  for(var i=0;i<=els.length;i++){
    if(i===els.length||isHead(els[i])){
      var from=unitHead<0?0:unitHead,hm=unitHead>=0&&has(els[unitHead],w);
      for(var j=from;j<i;j++){
        if(j===unitHead){continue}
        if(els[j].tagName==="HR")continue;
        if(hm||has(els[j],w)){vis[j]=true;matches++}
      }
      if(unitHead>=0&&(hm||vis.slice(from+1,i).some(Boolean)))vis[unitHead]=true;
      unitHead=i;
    }
  }
  var h2=-1;
  for(var k=0;k<=els.length;k++){
    if(k===els.length||els[k].tagName==="H2"){
      if(h2>=0&&!vis[h2]){for(var m=h2+1;m<k;m++)if(vis[m]){vis[h2]=true;break}}
      h2=k;
    }
  }
  els.forEach(function(e,i2){e.hidden=!vis[i2];if(vis[i2])mark(e,w)});
  navLinks.forEach(function(a){
    var h=document.getElementById(a.getAttribute("href").slice(1));
    if(h&&h.hidden)a.parentNode.hidden=true;
  });
  ends();spy();count.textContent=matches?matches+(matches===1?" match":" matches"):"No matches. Try fewer or different words.";
}
q.addEventListener("input",run);ends();spy();
document.addEventListener("keydown",function(e){
  if(e.key==="/"&&document.activeElement!==q&&!/input|textarea/i.test(document.activeElement.tagName)){e.preventDefault();q.focus()}
  else if(e.key==="Escape"&&document.activeElement===q){q.value="";run()}
});
})();
"""
FOOT = (f'<div class="ver"><a href="{REPO}/tree/main" rel="noopener">Wincraft v{VERSION}</a>'
        + (f' <span aria-hidden="true">·</span> <a class="sha" href="{REPO}/commit/{COMMIT}" rel="noopener" title="Latest commit on main">{COMMIT}</a>' if COMMIT else "") + "</div>"
        + '<a class="by" href="https://github.com/mactech404" rel="noopener" title="Damir Mustafic on GitHub">'
          '<img src="creator.png" alt="" width="28" height="28"><span>Created by Damir Mustafic</span></a>')
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Getting started with Wincraft</title>
<link rel="icon" type="image/png" href="logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=Raleway:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="wrap"><nav class="glass"><div class="brand"><img class="logo" src="logo.png" alt="" width="34" height="34">Wincraft guide</div><details class="menu" id="menu" open><summary>Steps and sections</summary><ol class="tl">{nav}</ol></details>{FOOT}</nav><div class="content"><div class="search liquid-glass"><label class="sr" for="q">Search the guide</label><input id="q" type="search" placeholder="Search the guide (press /)" autocomplete="off"><div id="count" role="status" aria-live="polite"></div></div><main>{"".join(parts)}</main></div></div>
<script>{JS}</script></body></html>"""
(ROOT / "docs/index.html").write_text(page)
print("wrote docs/index.html and plugins/wincraft/shared/help/getting-started.md")
