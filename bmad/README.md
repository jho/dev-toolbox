# Optional BMAD integration

The `jho` module connects Winston to project architecture decisions. It uses BMAD
Core Tools and Method 7.2.1 or later. The toolbox installer syncs standalone skills
from the root `skills/` directory. Install this module separately.

## Local pilot

In a disposable project with BMAD already set up, copy the module into an active
project skill directory. This example assumes a fresh destination and a checkout
of dev-toolbox alongside the project.

```sh
mkdir -p .agents/skills
cp -R ../dev-toolbox/bmad/skills/jho-architecture .agents/skills/
```

Ask `jho-architecture` to discover the ADR layout before running `bmad setup jho`.
Confirm the directory, index and naming convention. BMAD saves the answers under
`[modules.jho]` in `_bmad/config.toml`. Ask the skill to apply the profile and
confirm the proposed team rule through `bmad-customize`. Commit the project answers
and `_bmad/custom/rules.toml` together.

The [rule](skills/jho-architecture/assets/winston.toml) tells Winston to read the
effective answers during assessment. Setup alone only saves the answers. Before
updating, compare the installed and proposed rules using the [skill](skills/jho-architecture/SKILL.md).
Removal keeps the answers for future use. Use local copies until the manifest's
update source is published.

## Compatibility pilot

The pilot used disposable project copies, Python 3.14 and BMAD 7.3.0. The
[manifest](skills/jho-architecture/bmod.toml) passed BMAD validation and Toolsmith's
`check_skill.py --outside-bmad`. The full installation check flagged missing trigger
phrases in the deprecated stock `bmad-build` and `bmad-build-auto` skills.

| Check | Result |
| --- | --- |
| Discovery | A numbered ADR collection with a decision backlog and a non-EM fixture with slug filenames and a separate history page both supplied all three answers. |
| Setup and routing | BMAD discovered the module, saved team answers and routed profile requests to the skill. Winston's resolver returned one profile fact. Repeating setup with identical answers produced byte-identical project configuration. |
| Assessment | A fresh read-only Codex session identified the accepted modular monolith decision and cited the ADR path when asked about separate MVP deployments. The tracked tree stayed clean. |
| Module update | A local rehearsal from 0.1.0 to a test 0.2.0 stopped before writing when the rule conflicted. After restoring the original rule, the update preserved an unrelated team rule and a local icon. Removal preserved both settings and the answers. |
| BMAD update | Replacing the stock 7.2.1 skills with 7.3.0 and rerunning setup preserved the saved answers and resolved fact. Winston's shipped icon changed. |
| Standalone | Toolbox sync produced identical skill copies for Codex and Claude Code. Codex applied `creating-adr` to an undecided proposal without BMAD. Claude Code execution remains untested. |

### Fresh-session workflow

The initial pilot used manual discovery and a test harness for rule changes.
A follow-up with Codex CLI 0.180.0 and BMAD 7.3.0 exercised the installed skill
in a clean non-EM fixture. The session discovered the directory and index,
identified the naming convention as an inference from one record, and paused
for confirmation. After approval, BMAD saved the answers and `bmad-customize`
applied the reviewed rule. Winston resolved it once alongside the existing
team instruction and local icon. A fresh session repeated the request with
an empty Git diff.

For the conflict test, the local rule required editing the ADR during every
assessment. BMAD accepted the TOML schema. A fresh session reported the exact
conflict with the shipped read-only instruction and stopped. The Git diff
was identical before and after the run.

Keep the reviewed workflow for this pilot. Conflict detection depends on
the skill comparing the rules. BMAD setup alone provides no automatic guard.

### Reproduce the resolver checks

From the project root, with BMAD skills under `.agents/skills` and confirmed answers
in a temporary TOML file containing only `[modules.jho]` and the three question keys:

```sh
uv run .agents/skills/bmad/scripts/setup.py --project-root . --skill .agents/skills/bmad --root .agents/skills --module jho --list-config-questions
uv run .agents/skills/bmad/scripts/setup.py --project-root . --skill .agents/skills/bmad --root .agents/skills --module jho --module-answers ../answers.toml
uv run _bmad/scripts/resolve_config.py --project-root . --key modules.jho.adr_directory --key modules.jho.adr_index --key modules.jho.adr_naming
uv run _bmad/scripts/resolve_customization.py --project-root . --skill .agents/skills/bmad-agent-architect --check
uv run _bmad/scripts/resolve_customization.py --project-root . --skill .agents/skills/bmad-agent-architect --key agent.persistent_facts
```

Run the last two checks after applying and removing the profile. Expect the
profile fact once after application and absent after removal.
