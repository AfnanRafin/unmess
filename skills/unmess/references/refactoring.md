# Refactoring checks

| Finding | Evidence to gather | Smallest useful change |
| --- | --- | --- |
| Duplicated business rule | Compare callers, defaults, and error behavior | Share the rule when all callers should change together |
| Tangled control flow | Trace the normal path, early returns, and side effects | Name the decisions and flatten branches while preserving execution order |
| Unclear module boundary | Identify which dependencies, IO, or mutable state make changes difficult | Move code only where it improves ownership or makes a behavior independently testable |
| Suspected dead code | Check re-exports, dynamic loading, migrations, config, and scheduled jobs | Remove it after establishing that supported entry points no longer reach it |
| Dependency sprawl | Check runtime imports, build plugins, scripts, CI, and lockfile ownership | Remove confirmed unused packages with the package manager |
| Unsafe configuration | Locate embedded credentials, sensitive logging, or missing validation at a trust boundary | Use existing configuration and logging conventions, then verify that failure paths remain usable |
| Suspected performance issue | Compare representative timings, query counts, or resource use | Fix the measured bottleneck and compare the same workload afterward |

## Protect the edge cases

- Check whether omitted, null, empty, and zero values carry different meanings.
- Keep response shapes, status codes, ordering, and error behavior stable where callers rely on them.
- For mutations, verify retries, partial failures, and duplicate requests where supported.
- Prefer a test through an existing public entry point over tests coupled to a helper you are about to rewrite.
