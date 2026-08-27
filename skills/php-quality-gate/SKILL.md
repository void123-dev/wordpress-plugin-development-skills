---
name: php-quality-gate
description: Run and interpret configured PHP syntax, coding-standard, compatibility, static-analysis, test, and packaging checks as an evidence-based merge or release gate. Does not authorize unrelated auto-fixes, suppressions, baselines, or broad exclusions.
---

# PHP Quality Gate

Discover repository instructions, Composer scripts, PHPCS, PHPStan/Psalm, tests, runtime matrix, CI, and packaging. Use configured scripts.

Review the diff; syntax-check changed PHP; run coding standards/compatibility; static analysis; relevant tests; then project build/package and focused WordPress runtime checks. Run auto-fixers only when requested or within implementation and review their diff. Never weaken levels or add suppressions merely to turn the gate green.

Classify failures as introduced, pre-existing, environment/tooling, or not executed. Report exact checks and concise diagnostics. Return `PASS` only when every required check ran successfully; otherwise `CONDITIONAL` or `FAIL` with gaps.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
