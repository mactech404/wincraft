<!-- Wincraft v0.4.1 · Created 2026-11-28 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Optional: Wincraft cost guard

**Not part of the Wincraft plugin.** Claude's plugin directory only accepts command hooks from verified organizations, so this ships beside the plugin, not inside it. You install it yourself, in your own settings, if you want it.

It estimates your session's spend from token usage. When it passes a threshold (default $5), it tells Claude to stop and ask you: **continue**, **stop here**, or **continue and don't ask about cost again**. The estimate uses list prices per model family and leaves out subagent usage, so it is a guide, not a bill.

## Install

1. Save `cost-guard.py` somewhere permanent (for example `~/.claude/wincraft-cost-guard.py`).
2. Add this to `~/.claude/settings.json` (user-wide) or `.claude/settings.json` (one project), using your real path:

```json
{
  "hooks": {
    "PostToolUse": [
      { "hooks": [ { "type": "command", "command": "python3 -I /Users/you/.claude/wincraft-cost-guard.py" } ] }
    ]
  }
}
```

3. Optional, in your project's `product/config.yaml`:

```yaml
cost:
  warn: true      # false = never ask
  warn_usd: 5
```

## What it does

Python standard library only. It reads Claude Code's local session transcript and `product/config.yaml`, writes a tiny counter file to your system temp folder, and prints one message to Claude. It makes no network calls and sends nothing anywhere. It does nothing outside a project that has `product/config.yaml`.
