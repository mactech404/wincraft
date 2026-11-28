<!-- Wincraft v0.4.2 · Created 2026-11-28 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Extra evals that need a scaffold script

Two eval cases build a small fake project (a `CLAUDE.md`, persona files) before the run, using a shell script. Plugin directories don't accept scripts from unverified organizations, so these cases live here, outside the plugin folder.

- `context-pickup`: does Wincraft learn the project from its `CLAUDE.md`?
- `persona-scope`: does scope name the right persona from `product/personas/`?

## Run them (development only)

Copy the two folders into the plugin's `evals/` folder, run, then delete the copies before you commit:

```
cp -R extras/evals/context-pickup extras/evals/persona-scope plugins/wincraft/evals/
claude plugin eval plugins/wincraft --scaffold --ablation none --runs 1 --max-cost-usd 3 \
  --allow-tools Write --case 'context-pickup'
rm -rf plugins/wincraft/evals/context-pickup plugins/wincraft/evals/persona-scope
```

`--scaffold` runs those scripts as you, so only use it on files you trust. The other three eval cases in the plugin need no scaffold and run with the normal command.
