---
name: unmess
description: Audit and refactor messy or AI-generated code while preserving behavior. Use when asked to clean up a repository or module, simplify tangled logic, consolidate duplication, review dependency or configuration sprawl, or add targeted regression coverage before refactoring.
license: MIT
metadata:
  author: Afnan Rafin
  github: https://github.com/AfnanRafin
---

# Unmess

Make the next change easier to understand and safer to ship. Work within the requested scope and preserve public behavior unless the user requests a behavior change. See [Review and handoff](references/review-report.md) when writing an audit or verification summary.

## 1. Establish a baseline

- Identify entry points, callers, existing tests, and repository instructions. Note public APIs, configuration defaults, persisted data, and observable error behavior that the edit must preserve.
- Record the relevant existing changes and run the project's focused checks when possible. Capture pre-existing failures so the final report can distinguish them from regressions.
- In a large unfamiliar repository, optionally run `python scripts/inventory.py <project-root>` using the script path relative to this skill folder. It lists candidate files by size without reading their contents. Skip it when shell or Python access is unavailable.

## 2. Audit and choose a direction

- Point to concrete examples by file and symbol. Explain how each one makes a change harder or creates a realistic failure mode.
- Prioritize defects and fragile boundaries, followed by duplication and local readability problems. Choose the smallest changes that address the findings. For detailed decision criteria, see [Refactoring checks](references/refactoring.md).
- For an audit-only request, return the findings and a prioritized plan. For a cleanup request, give a short direction and proceed with the authorized edits.

## 3. Refactor in small passes

1. Pin affected behavior with existing tests or a targeted characterization test if a regression could otherwise go unnoticed.
2. Simplify local control flow and names. Reuse established helpers where the contracts match. Consolidate duplicated business rules once you can explain why the callers should change together.
3. Check touched boundaries for configuration, input validation, error handling, and retry behavior. Report exposed secrets by location without reproducing the value. Handle dependencies through the repository's package manager and confirm that code, scripts, and build configuration no longer reference a dependency before removing it.
4. Update affected documentation when commands, configuration, or usage change.

## 4. Verify and report

Rerun the baseline checks and exercise the affected entry point, including relevant edge cases. Review the diff for accidental behavior changes and unrelated edits. Report what changed, which checks ran and their results, and any remaining findings that affect the user's goal.

If you only have pasted code, work from the supplied context. Show the revised code or patch and give runnable verification steps. Label assumptions about callers and execution.
