---
name: jho-bmad
description: 'Configures the dev-toolbox integration for BMAD projects. Use when asked to set up the jho module, discover ADR conventions, or apply, verify, upgrade or remove Winston’s ADR profile. For an assessment or an ADR draft, invoke bmad-agent-architect.'
---
# dev-toolbox for BMAD

The `jho` module provides a profile that connects Winston to the project’s architecture decision records (ADRs).

Work in the current repository. Use its nearest ancestor containing `_bmad/` as {project-root} and this skill’s directory as {skill-root}. In a linked worktree, keep team writes in the current worktree. If BMAD is missing, offer `bmad` setup first.

## Discover and confirm

For removal, go directly to the rule comparison.

Read project guidance and inspect tracked Markdown files for decision headings, status fields and links to records. Sample filenames and follow index links. Distinguish a decision index from a backlog, and inspect the records for supersession. Propose the project-relative directory, index (or `none`) and naming convention with examples. Flag competing layouts or missing evidence. Stop before setup if the location is ambiguous or outside the repository.

Read saved answers with:

```sh
uv run "{project-root}/_bmad/scripts/resolve_config.py" --project-root "{project-root}" --key modules.jho.adr_directory --key modules.jho.adr_index --key modules.jho.adr_naming
```

Reuse valid answers. For missing answers, ask the user to confirm the proposed values and invoke `bmad` with `setup jho` to save them. For corrections use `bmad-customize` with team settings. Recheck the effective values and paths. Never infer a new choice over a saved answer.

## Apply, upgrade or remove

Read the rule ID from `assets/winston.toml` and look for that ID in `_bmad/custom/rules.toml`. Before writing, compare the entire local entry with the supplied rule by value, including its target and facts. Check personal and team rules and Winston overrides for duplicates or contradictory instructions.

For an upgrade, inspect the proposed release alongside the installed version before replacing it. If the local entry matches neither version, or if the previous version is unavailable and the entry differs from the proposal, report the diff and stop. Also stop on duplicate IDs, conflicting instructions or invalid TOML.

- Apply only if missing. On upgrade, replace only a matching previous rule that changed upstream.
- To remove, skip discovery and setup. Remove only the matching rule and retain the saved project answers.
- If already in the requested state, skip writes. Otherwise invoke `bmad-customize` with the exact rule diff for confirmation. Preserve every other entry.

## Verify

Use Winston’s actual installed skill path for the two checks below. Confirm the schema passes and the profile appears exactly once in the effective facts, or zero times after removal. Check unrelated settings against the original resolution. Report the effective layout, changed files and any remaining conflict.

```sh
uv run "{project-root}/_bmad/scripts/resolve_customization.py" --project-root "{project-root}" --skill "<Winston skill path>" --check
uv run "{project-root}/_bmad/scripts/resolve_customization.py" --project-root "{project-root}" --skill "<Winston skill path>" --key agent
```
