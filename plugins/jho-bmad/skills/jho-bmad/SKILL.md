---
name: jho-bmad
description: 'Configures the dev-toolbox integration for BMAD projects. Use when asked to set up the jho module, discover ADR conventions, or manage ADR and API contract profiles for BMAD agents. For an architecture assessment or an ADR draft, invoke bmad-agent-architect.'
---
# dev-toolbox for BMAD

The `jho` module provides independent profiles for architecture decision records (ADRs) and API contracts.

| Profile | Installed skill | Rule |
| --- | --- | --- |
| Winston — ADRs | `bmad-agent-architect` | `assets/winston.toml` |
| Sofia — ADRs | `bmad-agent-po` | `assets/sofia.toml` |
| Amelia — ADRs | `bmad-agent-dev` | `assets/amelia.toml` |
| Winston — API design | `bmad-agent-architect` | `assets/winston-api.toml` |
| Amelia — API verification | `bmad-agent-dev` | `assets/amelia-api.toml` |

Work only on the requested profiles. Ask which profiles to configure if unclear. Check that each selected agent is installed before applying its rule. For removal, use the rule ID even if the agent is no longer installed.

Work in the current repository. Use its nearest ancestor containing `_bmad/` as {project-root} and this skill’s directory as {skill-root}. In a linked worktree, keep team writes in the current worktree. If BMAD is missing, offer `bmad` setup first. When invoking setup, include the plugin’s `skills/` directory (the parent of {skill-root}) as a `--root` alongside the active BMAD skill roots.

## Check prerequisites

For removal, go directly to the rule comparison. Before enabling an API profile, check that the host can invoke the standalone `designing-api-contract` skill. If missing, explain how to install it from dev-toolbox and pause that profile. API profiles need no ADR settings. For API-only requests, skip ADR discovery and setup.

## Discover and confirm ADR conventions

Read project guidance and inspect tracked Markdown files for decision headings, status fields and links to records. Sample filenames and follow index links. Distinguish a decision index from a backlog, and inspect the records for supersession. Propose the project-relative directory, index (or `none`) and naming convention with examples. Flag competing layouts or missing evidence. Stop before setup if the location is ambiguous or outside the repository.

Read saved answers with:

```sh
uv run "{project-root}/_bmad/scripts/resolve_config.py" --project-root "{project-root}" --key modules.jho.adr_directory --key modules.jho.adr_index --key modules.jho.adr_naming
```

Reuse valid answers. For missing answers, ask the user to confirm the proposed values and invoke `bmad` with `setup jho` to save them. For corrections use `bmad-customize` with team settings. Recheck the effective values and paths. Never infer a new choice over a saved answer.

## Apply, upgrade or remove

For each selected profile, read the rule ID from its template and look for that ID in `_bmad/custom/rules.toml`. Before writing, compare the entire local entry with the supplied rule by value, including its target and facts. Check personal and team rules and the selected agents’ overrides for duplicates or contradictory instructions.

For an upgrade, inspect the proposed release alongside the installed version before replacing it. If the local entry matches neither version, or if the previous version is unavailable and the entry differs from the proposal, report the diff and stop. Also stop on duplicate IDs, conflicting instructions or invalid TOML.

- Apply only if missing. On upgrade, replace only a matching previous rule that changed upstream. Leave new profiles disabled unless requested.
- To remove, skip discovery and setup. Remove only the matching rule and retain the saved project answers.
- If already in the requested state, skip writes. Otherwise invoke `bmad-customize` with the exact rule diff for confirmation. Preserve every other entry.

## Verify

Run both checks for each selected agent using its installed skill path. Confirm the schema passes and each selected profile appears exactly once in the effective facts, or zero times after removal. Check unrelated settings against the original resolution. Report the active profiles, ADR layout when applicable, changed files and any remaining conflict.

```sh
uv run "{project-root}/_bmad/scripts/resolve_customization.py" --project-root "{project-root}" --skill "<agent skill path>" --check
uv run "{project-root}/_bmad/scripts/resolve_customization.py" --project-root "{project-root}" --skill "<agent skill path>" --key agent
```

For Sofia and Amelia, also check the rendered workflow. Confirm the selected instruction appears once and belongs to the intended agent. If the agent is absent after removal, verify that only its rule was removed and report that runtime verification requires the agent.

```sh
uv run --no-cache "{project-root}/_bmad/scripts/render_skill.py" --project-root "{project-root}" --skill "<agent skill path>" --require-version 2
```
