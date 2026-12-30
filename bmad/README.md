# dev-toolbox for BMAD

The `jho-bmad` plugin brings dev-toolbox workflows into BMAD projects. Use
`jho-api-contract` for API design and verification. Use `jho-bmad` to enable
one or more architecture decision record (ADR) profiles. Each profile uses
the same project settings and has its own team rule.

| Profile | When to use it |
| --- | --- |
| [Winston](../plugins/jho-bmad/skills/jho-bmad/assets/winston.toml) | Assess a proposal against accepted decisions without editing files. |
| [Sofia](../plugins/jho-bmad/skills/jho-bmad/assets/sofia.toml) | Flag conflicting ticket requirements or acceptance criteria before marking work ready. |
| [Amelia](../plugins/jho-bmad/skills/jho-bmad/assets/amelia.toml) | Stop before editing when a requested change conflicts with an accepted decision. |

## Usage

### 1. Install BMAD first

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) for BMAD's
Python scripts. If you already have [BMAD Core Tools and Method](https://docs.bmad-method.org/start/install-bmad/)
7.2.1 or later, skip to step 2.

**Codex**

```sh
codex plugin marketplace add bmad-code-org/bmad-plugins
codex plugin add bmad-core-tools@bmad
codex plugin add bmad-method@bmad
```

**Claude Code**

```sh
claude plugin marketplace add bmad-code-org/bmad-plugins
claude plugin install bmad-core-tools@bmad
claude plugin install bmad-method@bmad
```

For a new project, start a session in the project root and ask the `bmad`
skill to run `bmad setup`. In Claude Code, use `/bmad-core-tools:bmad setup`.
Answer the setup questions to initialize `_bmad/`.

### 2. Install the dev-toolbox plugin

If you previously copied `jho-bmad` or `jho-architecture` into a skills directory,
move that copy out first. BMAD expects one module named `jho`.

**Codex**

```sh
codex plugin marketplace add jho/dev-toolbox
codex plugin add jho-bmad@dev-toolbox
```

**Claude Code**

```sh
claude plugin marketplace add jho/dev-toolbox
claude plugin install jho-bmad@dev-toolbox
```

For a local checkout, use its absolute path instead of `jho/dev-toolbox` in
the marketplace command. Start a new session in your BMAD project so the
client loads the plugin.

### 3. Design or verify an API contract

The API skill works with an approved ticket or specification and the project's
existing API tooling. It works independently of ADR profile activation. In
Claude Code, invoke `/jho-bmad:jho-api-contract` or ask in chat.

> Winston, use jho-api-contract to design the API binding for this ticket.
> Map each operation to the approved requirement and flag any gaps in ownership.

> Amelia, use jho-api-contract to verify the implementation against the approved
> binding. Report evidence for each operation and check generated artifacts for drift.

For a design review, ask for the mapping in chat. To create the binding, ask
Winston to author it and regenerate the API artifacts. If the owning system or
behavior is unresolved, settle that decision first.

### 4. Configure ADR profiles (optional)

Ask the `jho-bmad` skill to configure the agents you choose. In Claude Code,
invoke `/jho-bmad:jho-bmad` or ask in chat.

> Use jho-bmad to discover our ADR conventions and apply the ADR profiles for Sofia and Amelia.

1. Confirm the ADR directory, index file and filename convention. If the project
   has no index, choose `none`. BMAD saves the answers under `[modules.jho]`
   in `_bmad/config.toml`. The skill reuses saved answers or runs `bmad setup jho`
   for missing ones.
2. Review the proposed rules for each selected agent.
   Approve the change through `bmad-customize` to activate the profiles in
   `_bmad/custom/rules.toml`. Setup alone only saves the answers.
3. Commit both project files so teammates share the same settings.

### Use the profiles

Start a fresh session and give the agent a concrete request.

- **Winston** — “Would deploying each interface separately conflict with an
  accepted ADR? Cite the decision and its path.”
- **Sofia** — “Review this cache ticket for readiness and propose any revisions
  to the acceptance criteria.”
- **Amelia** — “Implement the cache lifetime in this ticket.”

If the ticket specifies 30 minutes and an accepted ADR specifies ten, Sofia
should cite the decision and mark the criterion unresolved. Amelia should cite
the same decision and stop before editing. Resolve the conflict by correcting
the ticket or supplying a superseding decision.

### Verify, update or remove a profile

- **Verify** by asking `jho-bmad` to check the selected agents. Expect one
  instruction per enabled profile and the project's confirmed ADR paths.
- **Update** by asking `jho-bmad` to compare the current rules with the proposed
  version before replacing the installed skill. Review any conflicting local
  edits before approving changes. New profiles require explicit activation.
- **Remove** by asking `jho-bmad` to remove a named profile. Approve removal of
  its rule only. The other profiles and saved answers remain available.

### Update the plugin

Review any local rule edits before upgrading. Refresh the marketplace and
plugin in your client, then start a new session and run `bmad setup jho`.
Ask `jho-bmad` to verify the enabled profiles.

```sh
# Codex
codex plugin marketplace upgrade dev-toolbox
codex plugin add jho-bmad@dev-toolbox

# Claude Code
claude plugin marketplace update dev-toolbox
claude plugin update jho-bmad@dev-toolbox
```
