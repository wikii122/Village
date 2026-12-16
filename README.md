# Village

Village is an early bootstrap for a character-inspired team of development agents. Papa coordinates focused specialists and pauses at milestones for user input.

## Clients

* **VS Code Copilot:** install `plugins\claude` with **Chat: Install Plugin from Source**, then start a fresh session. The existing plugin was observed loading 14 agents and the Papa skill, and delegating to Architect. Invoke `/village:papa`. The current consolidated revision has not been live-tested.
* **Claude Code:** `plugins\claude` contains the Claude plugin; load it with `claude --plugin-dir D:\Projects\Village\plugins\claude` and invoke `/village:papa`. Claude was unavailable, so loading and delegation remain unverified.
* **Copilot CLI:** the separate `plugins\copilot` adapter is retained to avoid removing its existing capability. Try `copilot --plugin-dir D:\Projects\Village\plugins\copilot --agent village/village-papa`. This adapter has not been live-validated; CLI 1.0.4 previously found no agents when pointed at `plugins\claude`, which is not an equivalent substitute. In this environment the CLI executable currently cannot start because its extracted package is missing.

Agent instructions guide behavior but do not enforce permissions. The bootstrap is incomplete.

## Milestone checkpoints

A milestone is a user-meaningful, reviewable deliverable with acceptance evidence, not each subtask. Papa presents an Azrael checkpoint with completed work, verification and acceptance evidence, blockers, and next steps, then pauses for user direction by default. The user can explicitly opt out of pauses for the current task or session or request pauses again. A task direction overrides a session direction, and either overrides the project preference. Summaries still appear when pauses are disabled.

To set a project preference, with explicit user consent, create or update `.village.json` at the current project's root (not the plugin's root unless that is the project). For example:

```json
{"milestone_checkpoints": "continue"}
```

The entire file must be a JSON object with exactly one property, `milestone_checkpoints`, whose string value is `prompt` (pause, the default) or `continue` (skip checkpoint pauses). Duplicate keys, extra properties, and any other values are invalid. A missing, unreadable, malformed, or invalid file, or an undetermined project root, defaults to prompting unless an applicable explicit task or session direction overrides it. Papa reports unreadable or malformed files and invalid values or other schema errors. Village does not silently create or change this file; persistent preference changes require explicit user consent.

Skipping a pause does not bypass higher-priority approvals, unresolved requirements, active security authorization, or safety boundaries. If interaction is unavailable when a pause is required, Papa stops and reports the blocked checkpoint unless an applicable opt-out already exists and no other boundary requires stopping. These are model-guided instructions, not hard enforcement.

## Maintaining roles

The source of truth is `plugins/claude/agents/*.md` plus `plugins/claude/skills/papa/SKILL.md`. Edit those files, not the Copilot adapter. The adapter preserves names, tool selections, and the coordinator's host-specific agent references. Handy and Papa intentionally omit explicit tools in both formats. The source format is deliberately limited to the existing `name`, `description`, and optional `tools` frontmatter; unsupported metadata or Claude tools fail rather than being silently lost.

With Python 3.10+ and no third-party packages, from the repository root:

```powershell
python plugins/generate-agents.py
python plugins/generate-agents.py --check
python -m unittest discover -s plugins -p "test_*.py"
```

The first command updates the Copilot adapter; `--check` reports missing, stale, or unexpected adapter roles without writing. Unexpected roles are never deleted automatically. Review and include both source and regenerated adapter files together.
