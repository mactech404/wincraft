#!/usr/bin/env python3
# Wincraft v0.4.0 · Created 2026-11-27 21:13 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License
"""Wincraft cost guard (PostToolUse hook).

Estimates this session's spend from the transcript's token usage. Each time the
estimate crosses another multiple of cost.warn_usd (default $5), it tells Claude
to stop and ask the person whether to continue. Does nothing outside a Wincraft
project (no product/config.yaml) or when cost.warn is false.

It is an ESTIMATE: it uses list prices per model family and excludes subagent
usage. Override rates under cost.rates in product/config.yaml.
"""
import json, os, re, sys, tempfile

DEFAULT_RATES = {  # USD per million tokens: input, output, cache_write, cache_read
    "opus": (15.0, 75.0, 18.75, 1.5),
    "sonnet": (3.0, 15.0, 3.75, 0.30),
    "haiku": (1.0, 5.0, 1.25, 0.10),
}

def read_cfg(cwd):
    path = os.path.join(cwd, "product", "config.yaml")
    if not os.path.isfile(path):
        return None
    text = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"^cost:\s*\n((?:[ \t]+.*\n?|\n)*)", text, re.M)
    block = m.group(1) if m else ""
    def val(key, default):
        mm = re.search(rf"^\s+{key}:\s*([^\s#]+)", block, re.M)
        return mm.group(1).strip("\"'") if mm else default
    return {"warn": val("warn", "true").lower() != "false",
            "warn_usd": float(val("warn_usd", "5") or 5)}

def estimate(transcript):
    best = {}  # message id -> (model, usage); streamed lines repeat, keep the largest
    try:
        with open(transcript, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                msg = e.get("message") if isinstance(e, dict) else None
                if not isinstance(msg, dict) or e.get("isSidechain"):
                    continue
                u = msg.get("usage")
                if not isinstance(u, dict):
                    continue
                mid = msg.get("id") or e.get("uuid") or str(len(best))
                size = sum(int(u.get(k) or 0) for k in
                           ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
                if mid not in best or size >= best[mid][2]:
                    best[mid] = (str(msg.get("model", "")), u, size)
    except OSError:
        return 0.0
    total = 0.0
    for model, u, _ in best.values():
        fam = next((k for k in DEFAULT_RATES if k in model.lower()), "sonnet")
        i, o, cw, cr = DEFAULT_RATES[fam]
        total += (int(u.get("input_tokens") or 0) * i + int(u.get("output_tokens") or 0) * o +
                  int(u.get("cache_creation_input_tokens") or 0) * cw +
                  int(u.get("cache_read_input_tokens") or 0) * cr) / 1e6
    return total

def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return
    cwd = data.get("cwd") or os.getcwd()
    cfg = read_cfg(cwd)
    if not cfg or not cfg["warn"] or cfg["warn_usd"] <= 0:
        return
    transcript = data.get("transcript_path")
    if not transcript:
        return
    cost = estimate(transcript)
    level = int(cost // cfg["warn_usd"])
    if level < 1:
        return
    sid = re.sub(r"[^A-Za-z0-9_-]", "", str(data.get("session_id", "x")))
    state = os.path.join(tempfile.gettempdir(), f"wincraft-cost-{sid}.json")
    last = 0
    try:
        last = json.load(open(state)).get("level", 0)
    except (OSError, ValueError):
        pass
    if level <= last:
        return
    try:
        json.dump({"level": level}, open(state, "w"))
    except OSError:
        pass
    msg = (
        f"WINCRAFT COST CHECK: this session's estimated spend has passed about ${cfg['warn_usd'] * level:.0f} "
        f"(estimate ${cost:.2f}; list prices, excludes subagents). Before doing anything else, stop and ask the person, "
        "in two sentences, whether to continue. Say what has been done so far and what the next step is. Offer exactly: "
        "**continue**, **stop here** (nothing is lost; the files are saved and you can resume later), or "
        "**continue and don't ask about cost again**. If they choose the last one, set `cost.warn: false` in "
        "`product/config.yaml` (add a `cost:` block if missing) and confirm in one line. If they choose continue, "
        f"you will be asked again at the next ${cfg['warn_usd']:.0f}. Do not continue the task until they answer."
    )
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}))

if __name__ == "__main__":
    main()
