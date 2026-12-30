# dev-toolbox for BMAD

The optional `jho` module helps BMAD agents use your project's architecture
decision records (ADRs). Choose one or more profiles. Each uses the same
project settings and has its own team rule.

| Profile | When to use it |
| --- | --- |
| [Winston](skills/jho-bmad/assets/winston.toml) | Assess a proposal against accepted decisions without editing files. |
| [Sofia](skills/jho-bmad/assets/sofia.toml) | Flag conflicting ticket requirements or acceptance criteria before marking work ready. |
| [Amelia](skills/jho-bmad/assets/amelia.toml) | Stop before editing when a requested change conflicts with an accepted decision. |

## Usage

### Install in an existing BMAD project

Use BMAD Core Tools and Method 7.2.1 or later, including `bmad-customize` and
`bmad-agent-architect`. For Sofia, install `bmad-agent-po`. For Amelia, install
`bmad-agent-dev`. From your project root, copy the module into the skill
directory your agent uses. This example assumes a sibling `dev-toolbox` checkout
and a project that loads skills from `.agents/skills`.

```sh
mkdir -p .agents/skills
cp -R ../dev-toolbox/bmad/skills/jho-bmad .agents/skills/
```

Start a new agent session in the project. The skill is **`jho-bmad`** and the
BMAD module code is **`jho`**.

### Configure profiles

Name the agents you want to configure.

> Use jho-bmad to discover our ADR conventions and apply the ADR profiles for Sofia and Amelia.

1. Confirm the ADR directory, index file and filename convention. If the project
   has no index, choose `none`. The skill uses `bmad setup jho` to save those
   answers under `[modules.jho]` in `_bmad/config.toml`.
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

### Switch from the earlier draft

If you installed `jho-architecture`, move its folder out of the active skill
directory before installing `jho-bmad`. Both folders declare the same module
code. Run `bmad setup jho` and verify the profile. The rule ID stays the same,
so the existing project rule still applies.
