# Village

Village is an early bootstrap for a character-inspired team of development agents. Papa coordinates focused specialists and pauses at milestones for user input.

## Clients

* **VS Code Copilot:** register `plugins\copilot` with the experimental `chat.pluginLocations` setting for development, or install it using **Chat: Install Plugin from Source**, then start a fresh session and select **Village Chief**. Installing from source may use a cached copy. This generated adapter names Papa and marks specialists `user-invocable: false`, intending to expose Papa and hide specialists from top-level choices. Plugin loading, display, hiding, and delegation with this adapter have not been live-tested; delegation to hidden helpers depends on host support. Earlier, the different `plugins\claude` root loaded 14 agents and the Papa skill and delegated to Architect, but its Claude-format metadata does not provide these Copilot visibility settings. Disable the old registration before using the Copilot root to avoid duplicate plugins.
* **Claude Code:** `plugins\claude` contains the Claude plugin; load it with `claude --plugin-dir D:\Projects\Village\plugins\claude` and invoke `/village:papa`. Claude was unavailable, so loading and delegation remain unverified.
* **Copilot CLI:** the separate `plugins\copilot` adapter is retained to avoid removing its existing capability. Try `copilot --plugin-dir D:\Projects\Village\plugins\copilot`; the selection syntax for the renamed Papa agent has not been verified. This adapter has not been live-validated; CLI 1.0.4 previously found no agents when pointed at `plugins\claude`, which is not an equivalent substitute. In this environment the CLI executable currently cannot start because its extracted package is missing.

When Claude Code is available, validate its plugin in stages: run `claude plugin validate D:\Projects\Village\plugins\claude`, then `claude --plugin-dir D:\Projects\Village\plugins\claude plugin list` to check session-only discovery. Start Claude Code with the same `--plugin-dir` argument, invoke `/village:papa`, and request a bounded, read-only task that should be delegated to Architect. Confirm that the session actually invokes the packaged agent and that Papa reports its result; successful manifest validation or plugin listing alone does not verify delegation. These Claude checks have not been run here. See the [Claude Code plugin commands reference](https://code.claude.com/docs/en/plugins/cli-reference).

Agent instructions guide behavior but do not enforce permissions. The bootstrap is incomplete.

Papa introduces himself with the Chief definition revision, speaks in the first person, and delegates actionable project work, including small tasks, while handling conversational responses directly. If delegation is unavailable or blocked, Papa reports the limitation and pauses for direction.

After selecting or invoking Papa in a supported client, describe your goal, constraints, and acceptance criteria in the conversation. For example: “Add an export feature in reviewable milestones; preserve existing changes and show me the verification before continuing.” Papa should clarify material ambiguity and propose a plan. The same role instructions do not guarantee that each client can load agents, delegate, or provide the same tools.

## The team

Papa coordinates and integrates the work; the following are specialist definitions, not a promise that every host makes them available:

| Specialist | Focus |
| --- | --- |
| Architect | System architecture, technical trade-offs, and reviewable milestones |
| Tailor | Assignable task breakdowns with dependencies, file boundaries, and completion criteria |
| Handy | Scoped features and evidence-based defect fixes |
| Alchemist | Algorithms and data structures using complexity analysis and performance evidence |
| Farmer | Data models, persistence, indexing, migrations, and data integrity |
| Diplomat | Public APIs, integration contracts, versioning, and backward compatibility |
| Vanity | Intuitive, visually consistent, responsive, and accessible interfaces |
| Lookout | Logging, metrics, tracing, diagnostics, and operational visibility |
| Marco | Build, packaging, and CI/CD configuration; release and rollback planning |
| Poet | Accurate documentation, examples, setup instructions, and technical guides |
| Reporter | Current, authoritative external research with citations |
| Hunter | Independent functional, integration, and regression testing with evidence |
| Hefty | Authorized performance, scalability, resource, and load testing |
| Brainy | Independent review for correctness, regressions, contracts, and verification |
| Lazy | Minimality and the smallest complete solution |
| Jokey | Prioritized unusual inputs, boundary conditions, misuse, and failure scenarios for Hunter |
| Smurfette | Independent acceptance-criteria validation against delivered work and evidence |
| Gargamel | Security requirements, threat models, defensive controls, and evidence review |
| Narrator | Milestone evidence, unresolved findings, risks, and next-step advice for Papa |
| Tracker | Git change inspection, scoped checkpoints, and separately authorized commits and syncs |
| Nosey | Code, dependency, data-flow, and convention tracing with source references |
| Clumsy | Reproduction and root-cause isolation without code or test changes |
| Miner | Dependency upgrades, compatibility migrations, deprecations, and code adaptations |

### Delegation and permissions

Papa is instructed to delegate meaningful project work after minimal triage, give delegated tasks their goal, context, requirements, constraints, allowed edits, expected result, and verification, then inspect and integrate the returned work. Conversational responses can stay with Papa. Interactive child sessions and temporary task-scoped roles are options only where supported; temporary roles are not permanent Village agents. If required delegation is unavailable, Papa reports the limitation and pauses for direction; required reviews cannot silently be replaced.

Concurrent workers may share the same worktree. Papa should avoid simultaneous edits to the same files, sequence dependent work, and coordinate separate workspaces only if available. A delegated completion claim is not verification, and agents should not claim a specialist ran when it did not.

### Cost and context

Delegation adds calls and uses context, but smaller tasks may run on cheaper models. Overall cost depends on model selection, context, number of calls, and host pricing; delegation can reduce or increase it. Keep assignments narrow, provide only relevant context, avoid redundant parallel workers, and use child sessions only when ongoing interaction or retained context justifies them. Village does not pin models or control host billing.

The Claude source gives read/search-only tools to Architect, Narrator, Brainy, Gargamel, Tailor, Lazy, Jokey, Nosey, and Smurfette. Reporter has web search/fetch tools without workspace access. Diplomat, Lookout, Alchemist, Farmer, Marco, Vanity, Poet, and Miner have read/search/edit tools. Hefty, Hunter, and Clumsy additionally have execution tools for assigned testing or reproduction; Tracker has execution tools for Git work. Handy and Papa omit explicit tool lists. The generator maps declared selections to Copilot tool names; omitted lists are not a grant or a guarantee of any particular defaults. A role's intended duties do not prove that a host supplies the tools needed to perform them. Actual tool access and approvals depend on the host and its configuration; role instructions and declared tool lists are not a security boundary.

Papa should choose one primary specialist whose expertise matches the task's main deliverable, using Handy for general or cross-cutting implementation. Add supporting specialists only for distinct expertise, independent verification, or required review. For dependency upgrades, Miner plans the upgrade, an authorized implementer owns manifest and lockfile edits and installation, and Hunter independently verifies without rewriting those files. The roles overlap intentionally at review boundaries: Jokey designs scenarios for Hunter; Hunter supplies test evidence to Smurfette; Brainy reviews code independently.

## Example: a multi-milestone change

Suppose you request an export feature and agree on its scope and acceptance criteria:

1. Papa may ask Architect to plan a first reviewable milestone, such as a working export for one format. Handy implements bounded changes; Hunter independently checks the expected behavior and regressions where tools are available. Brainy can review the code. Smurfette validates the substantial implementation against the agreed criteria, using Hunter's evidence.
2. Papa integrates findings, verifies the combined work, and presents a Narrator checkpoint with results, unverified items, blockers, and the proposed next milestone. In a Git project, the checkpoint also offers a commit for milestone changes and optionally a sync, each requiring separate authorization. By default, Papa waits for your direction.
3. After you agree to continue, a second milestone might add a separately agreed format and update documentation with Poet. Its implementation and acceptance are checked again before the next checkpoint. If the change is security-sensitive, Smurfette validates acceptance and Gargamel reviews security, even when it is small. If a required reviewer cannot complete the review, Papa reports the blocker and pauses rather than claiming validation.

This is an illustrative workflow, not a record of agents or tests run. Parallel work is suitable only when dependencies and edit scopes do not conflict; the host must actually support the required delegation and tools.

## Functional verification

Hunter Smurf independently designs and executes functional and regression checks for implementation changes, reporting actual results, failures, and coverage limitations. Papa assigns the expected behavior, permitted test edits, and safety limits after implementation. Hunter supplies evidence to Smurfette, who owns requirements and acceptance validation; Hefty owns performance, load, and stress testing, while Brainy reviews code independently. Existing implementer checks remain valuable and are not a substitute for independent testing when it is needed.

## Active security testing

Gargamel has read-only tools: it can analyze and plan, but cannot execute active tests. Papa first identifies targets and scope explicitly authorized by the user, presents a plan with methods, expected effects, boundaries, exclusions, and stop conditions, and obtains explicit approval of that specific plan. General task approval or skipping checkpoints is not approval.

Only then may Papa hand the approved plan to an available worker with suitable execution tools. The worker must stay within the plan, stop if its scope or effects would be exceeded or approval is withdrawn, and report actions performed, evidence, errors, and limitations. Changes to targets, methods, or effects require renewed approval before testing continues. If scope or authorization is unclear or no suitable worker is available, stop and report the blocker. Gargamel may analyze the returned evidence; proposed and executed tests must be distinguished. This is an instruction-based workflow, not an enforcement mechanism.

Before handoff, Papa must establish how to contact the active worker and track its test operations; if the host cannot notify the worker while active, do not start the handoff. On withdrawal, Papa stops issuing tests and sends an immediate stop instruction. In this Copilot host, `write_agent` steers a running agent at its next processing opportunity; `send_message` with `delivery: "steer"` can steer a reachable child chat. Neither guarantees an in-flight operation has stopped. Papa uses any available, appropriately scoped stop control for the specific test operation (for example, `stop_powershell` for an accessible, known shell ID) and checks the worker and its test processes. Do not assume an agent cancellation tool exists or terminate unrelated processes.

If the worker or its test processes cannot be confirmed stopped, Papa reports what is known and what may still be running, and asks the user or responsible operator to stop or verify them using host controls. No replacement or resumed tests should run while the stop is uncertain; later testing requires a newly approved specific plan. Interrupted results are incomplete: report observed evidence and uncertainty separately, without claiming tests passed or stopped without evidence. A worker acknowledgement or completed agent status alone does not prove external processes stopped.

## Milestone checkpoints

A milestone is a user-meaningful, reviewable deliverable with acceptance evidence, not each subtask. Papa presents a Narrator checkpoint with completed work, verification and acceptance evidence, blockers, and next steps, then pauses for user direction by default. The user can explicitly opt out of pauses for the current task or session or request pauses again. A task direction overrides a session direction, and either overrides the project preference. Permission to proceed past one checkpoint does not by itself opt out of later pauses. Summaries still appear when pauses are disabled.

Before a substantial implementation checkpoint, Papa delegates independent acceptance validation to Smurfette. For security-sensitive work, including changes to security workflows, Papa delegates both acceptance validation to Smurfette and a security review to Gargamel, even for small changes. Papa follows up on villager findings directly or with an appropriate specialist, verifies fixes, and explains unresolved concerns. If a required reviewer cannot complete the review, Papa reports the blocker and pauses for user direction.

At a Git checkpoint Papa inspects the worktree and offers a commit when there are milestone changes, plus an optional sync, with separate explicit authorization for each. Tracker Smurf can help inspect and perform approved operations. Agree on the exact commit scope; do not stage unrelated changes or include unrelated staged changes. If mixed edits or the index cannot safely be excluded, stop and ask. No commit, sync, or history rewrite is automatic; errors and non-Git projects are reported. Stop and ask before an operation requiring a rewrite, destructive action, conflict resolution, or force push; force pushing, discarding work, and amending require explicit permission. Skipping checkpoint pauses does not authorize Git actions.

To set a project preference, with explicit user consent, create or update `.village.json` at the current project's root (not the plugin's root unless that is the project). For example:

```json
{"milestone_checkpoints": "continue"}
```

The entire file must be a JSON object with exactly one property, `milestone_checkpoints`, whose string value is `prompt` (pause, the default) or `continue` (skip checkpoint pauses). Duplicate keys, extra properties, and any other values are invalid. A missing, unreadable, malformed, or invalid file, or an undetermined project root, defaults to prompting unless an applicable explicit task or session direction overrides it. Papa reports unreadable or malformed files and invalid values or other schema errors. Village does not silently create or change this file; persistent preference changes require explicit user consent.

Skipping a pause does not bypass higher-priority approvals, unresolved requirements, active security authorization, or safety boundaries. Papa reports unresolved blockers, including failed or incomplete required verification and unresolved actionable findings, without claiming acceptance or proceeding with work that depends on their resolution. Papa resolves them when possible and pauses for user direction when they cannot be resolved safely without it. If interaction is unavailable when a pause is required, Papa stops and reports the blocked checkpoint unless an applicable opt-out already exists and no other boundary requires stopping. These are model-guided instructions, not hard enforcement.

## Maintaining roles

The source of truth is `plugins/claude/agents/*.md` plus `plugins/claude/skills/papa/SKILL.md`. Edit those files, not the Copilot adapter. The adapter gives Papa the Copilot display name `Village Chief`, marks specialists non-user-invocable, translates tool selections, and adapts the coordinator's host-specific agent references. Tracker's Claude `Bash` maps explicitly to Copilot `execute`; Handy and Papa intentionally omit explicit tools in both formats. The source format is deliberately limited to the existing `name`, `description`, and optional `tools` frontmatter; unsupported metadata or Claude tools fail rather than being silently lost.

To add a permanent specialist, create `plugins/claude/agents/<role>.md` with a lowercase, hyphen-compatible filename and matching `name`. Follow an existing role's exact frontmatter order (`name`, `description`, then optional `tools`), blank line, and instruction body; use only the tool names supported by `TOOL_MAP` in the generator. Define the role's scope and expected result, and choose tools appropriate to that scope. Papa is a skill, not an agent file; update its instructions if the coordinator needs explicit guidance for the new role. Regeneration discovers source agent files but does not automatically add such guidance or prove that a host will load or delegate to the role.

With Python 3.10+ and no third-party packages, from the repository root:

```powershell
python plugins/generate-agents.py
python plugins/generate-agents.py --check
```

The first command updates the Copilot adapter; `--check` reports missing, stale, or unexpected adapter roles without writing. When the Chief source changes, regeneration increments its revision using the existing generated Chief as the baseline, and updates the source as well. Multiple edits made before regeneration receive one revision; if the generated Chief is missing, its previous revision cannot be inferred. Do not edit the revision manually. Unexpected roles are never deleted automatically. Review and include both source and regenerated adapter files together.

### Refreshing a local plugin

After updating the adapter, try a fresh Copilot session and reselect Village Chief. If it still loads stale definitions, a [reported VS Code Agent Host issue](https://github.com/microsoft/vscode/issues/347835) can prevent local plugin updates from being copied when only nested files change. The issue suggests updating the plugin root's modification time, running **Developer: Restart Local Agents Host** from the Command Palette, and starting a fresh session:

```powershell
[System.IO.Directory]::SetLastWriteTime('D:\Projects\Village\plugins\copilot', (Get-Date))
```

Replace the example path with your plugin root. Restarting the Agent Host may interrupt running sessions. This workaround did not refresh the cached Chief in one local test; installing `plugins\copilot` again with **Chat: Install Plugin from Source** and starting an independent session did load Chief revision 1. If duplicate Village plugins appear, disable the older registration to avoid ambiguity. Check the revision stated by the Chief in a fresh session rather than assuming either method refreshed it.
