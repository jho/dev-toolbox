# dev-toolbox for BMAD

The optional `jho` module connects BMAD agents to project conventions. Its first
profile helps Winston, the architect, check proposals against existing architecture
decision records (ADRs). The toolbox installer handles standalone skills separately.

## Usage

### Install in an existing BMAD project

Use BMAD Core Tools and Method 7.2.1 or later, including `bmad-customize` and
`bmad-agent-architect`. From your project root, copy the module into the skill
directory your agent uses. This example assumes a sibling `dev-toolbox` checkout
and a project that loads skills from `.agents/skills`.

```sh
mkdir -p .agents/skills
cp -R ../dev-toolbox/bmad/skills/jho-bmad .agents/skills/
```

Start a new agent session in the project. The skill is **`jho-bmad`** and the
BMAD module code is **`jho`**.

### Configure Winston

Ask your agent to configure the profile.

> Use jho-bmad to discover our ADR conventions and apply Winston’s ADR profile.

1. Confirm the ADR directory, index file and filename convention. If the project
   has no index, choose `none`. The skill uses `bmad setup jho` to save those
   answers under `[modules.jho]` in `_bmad/config.toml`.
2. Review the proposed [Winston rule](skills/jho-bmad/assets/winston.toml).
   Approve the change through `bmad-customize` to activate the profile in
   `_bmad/custom/rules.toml`. Setup alone only saves the answers.
3. Commit both project files so teammates share the same settings.

### Assess a change

Start a fresh session and ask Winston about a concrete proposal.

> Winston, would splitting our application into independently deployed services
> conflict with an accepted ADR? Cite the decision and its path. Leave the
> repository unchanged.

Winston should explain any conflict and identify missing or inconsistent evidence.
For a different architecture, substitute a proposal that touches an existing decision.

### Verify, update or remove the profile

- **Verify** by asking `jho-bmad` to check Winston’s effective settings. Expect
  one profile instruction and the project’s confirmed ADR paths.
- **Update** by asking `jho-bmad` to compare the current rule with the proposed
  version before replacing the installed skill. Review any conflicting local
  edits before approving a change. BMAD validates the schema and the skill
  checks the rule’s content.
- **Remove** by asking `jho-bmad` to remove Winston’s ADR profile. Approve the
  removal of the `jho-architecture` rule only. The saved answers remain available
  if you reapply the profile.

### Switch from the earlier draft

If you installed `jho-architecture`, move its folder out of the active skill
directory before installing `jho-bmad`. Both folders declare the same module
code. Run `bmad setup jho` and verify the profile. The rule ID stays the same,
so the existing project rule still applies.
