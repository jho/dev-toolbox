---
name: jho-api-contract
description: 'Maps approved requirements to application API bindings and verifies implementations against the contract. Use when asking Winston to design an API from a ticket or Amelia to verify an implementation, TypeSpec binding or generated OpenAPI.'
---
# API contracts

Read [the contract guidance](references/designing-api-contract.md) in full. Use the current repository's tooling and conventions. The ticket or approved specification defines the behavior. The binding defines how callers access it.

## Establish the source

1. Read the ticket, its linked requirements and constraints, and the relevant API and authorization decisions. Check the current API source, generated artifacts and project validation commands. Use the project's existing source format. An Event Model is optional.
2. For each requested operation, identify the owning system, approved behavior, caller and authorization scope. Cite the requirement ID or path. Check for existing routes and shared models before proposing additions.
3. If behavior, ownership or authority is unresolved, identify the affected operation and ask for the missing decision. Stop before adding a route or changing files. A proposed URL alone does not establish ownership.

## Design with Winston

Use the contract guidance to map each operation to its source, reuse approved types and explain transport projections. Specify who supplies each identity field, what the caller can see and what errors are exposed. Follow the project's accepted API conventions.

For a design review, present the mapping and decisions in chat. When asked to author the binding, update the source and regenerate outputs using project commands. Report the binding paths, mapping, validation results and any remaining decisions. Leave implementation to Amelia.

## Verify with Amelia

Read the approved binding and trace each operation to its handler, authorization checks and tests. Compare request and response shapes, status codes and failure behavior. Run the project's applicable compiler, generator, drift and contract checks. Use a temporary output directory for regeneration during review and compare with the checked-in artifacts. Preserve pre-existing changes.

For each operation report its requirement, binding, implementation, evidence and outcome. Identify any missing checks or mismatches. A successful compile alone cannot establish runtime behavior. For a verification request, report discrepancies without editing the binding, generated files or implementation. If the contract itself is ambiguous, return the question to Winston.
