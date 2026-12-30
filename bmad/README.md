# dev-toolbox for BMAD

The `jho-bmad` plugin connects BMAD agents to dev-toolbox workflows. Enable
the profiles you need. Each has its own team rule.

| Profile | When to use it |
| --- | --- |
| [Winston — ADRs](../plugins/jho-bmad/skills/jho-bmad/assets/winston.toml) | Assess a proposal against accepted decisions without editing files. |
| [Sofia — ADRs](../plugins/jho-bmad/skills/jho-bmad/assets/sofia.toml) | Flag conflicting ticket requirements or acceptance criteria before marking work ready. |
| [Amelia — ADRs](../plugins/jho-bmad/skills/jho-bmad/assets/amelia.toml) | Stop before editing when a requested change conflicts with an accepted decision. |
| [Winston — API design](../plugins/jho-bmad/skills/jho-bmad/assets/winston-api.toml) | Design or review an API binding from approved requirements. |
| [Amelia — API verification](../plugins/jho-bmad/skills/jho-bmad/assets/amelia-api.toml) | Verify implementation and generated artifacts against the binding. |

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

### 3. Enable API contracts (optional)

Install the standalone [designing-api-contract](../skills/designing-api-contract/SKILL.md)
skill in the same client. If you already use dev-toolbox, run `dev-toolbox update`
to refresh your skills. Otherwise, from a dev-toolbox checkout run the installer
for your client.

```sh
# Codex
./install.sh --surface codex

# Claude Code
./install.sh --surface claude
```

Start a new session in the project and ask:

> Use jho-bmad to enable API design for Winston and API verification for Amelia.

Review the proposed rules through `bmad-customize` and commit
`_bmad/custom/rules.toml`. These profiles work independently of ADR setup.
In a new session, ask the agents directly:

> Winston, design an API binding for this approved ticket.

> Amelia, verify the implementation against the approved binding.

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
