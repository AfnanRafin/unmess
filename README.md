# Unmess

An AI skill for refactoring messy code without breaking the behavior people rely on.

Created by [Afnan Rafin](https://github.com/AfnanRafin).

Unmess traces what the code does, identifies where changes are risky, and works through small refactoring passes. It can audit a single function, a module, or a repository. The core workflow is plain Markdown and works without the optional Python helper.

## Install

Download or copy this folder, then choose the setup for your assistant.

| Assistant | Setup |
| --- | --- |
| Codex | Copy the entire `skills/unmess` folder to `.agents/skills/unmess` in your project or `~/.agents/skills/unmess` for your account. |
| Claude Code | Copy the entire `skills/unmess` folder to `.claude/skills/unmess` in your project or `~/.claude/skills/unmess` for your account. |
| Another Agent Skills host | Import the entire `skills/unmess` folder using your host's skill discovery or upload mechanism. |
| ChatGPT or another chat assistant | Attach [SKILL.md](skills/unmess/SKILL.md) or paste its contents, then include the relevant code and your request. Attach [Refactoring checks](skills/unmess/references/refactoring.md) if the assistant needs that reference. |

To try the local Claude Code plugin, run this from the project you want to clean up:

```bash
claude --plugin-dir "/absolute/path/to/unmess"
```

The plugin path points to the folder containing `.claude-plugin`. Use either the plugin or the copied skill for a given session.

For a persistent local Claude Code install, register the folder as a marketplace:

```powershell
claude plugin marketplace add C:/Unmess
claude plugin install unmess@unmess-local
```

To build a skill ZIP for sharing or for an assistant that accepts Agent Skills uploads, run `python scripts/package_skill.py` from this folder. The archive is written to `.dist/unmess.zip`.

## Use

```text
$unmess Audit this repository and prioritize the three highest-impact fixes. Keep it read-only.
/unmess Clean up src/orders and preserve its public API.
Follow the attached Unmess skill. Refactor this code and show how to verify the edge cases.
```

The first example is for Codex. The second is for a copied Claude Code skill. Use `/unmess:unmess` when loaded as a Claude Code plugin.

## What it does

- **Baseline.** Trace entry points, record existing failures, and identify behavior callers rely on.
- **Audit.** Locate duplicated rules, tangled branches, fragile configuration, and gaps in coverage.
- **Refactor.** Make focused edits in the project's existing style and reuse its conventions.
- **Verify.** Rerun the relevant checks and report any behavior that still needs verification.

Try the workflow on the [shipping-cost example](examples/shipping.md).

## Optional helper

The inventory script needs Python 3.12 or later and uses only the standard library. From this folder, run:

```bash
python skills/unmess/scripts/inventory.py /path/to/project --limit 15
python -B -m unittest discover -s tests -v
```

The first command lists source paths and sizes as JSON to help orient an audit. The second checks the inventory helper, distribution ZIP, Markdown links, plugin metadata, and before-and-after examples. GitHub Actions runs the suite on Windows and Linux.

## License

[MIT](LICENSE)
