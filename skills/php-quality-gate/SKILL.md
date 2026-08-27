---
name: php-quality-gate
description: Verify a PHP change, merge candidate, or release with configured syntax, coding-standard, compatibility, static-analysis, test, and packaging checks. Use when an evidence-based quality gate is requested, not as a substitute for implementation or code review.
---

# PHP Quality Gate

## Workflow

1. Discover repository instructions, changed files, configured scripts, runtime matrix, CI, tests, and packaging rules.
2. Run cheap required checks first: diff hygiene and PHP syntax.
3. Run configured coding standards, compatibility, and static analysis without weakening them.
4. Run relevant automated and focused runtime tests plus packaging checks.
5. Classify every failure or omission and return the gate state with evidence.

Review the diff; syntax-check changed PHP; run coding standards/compatibility; static analysis; relevant tests; then project build/package and focused WordPress runtime checks. Run auto-fixers only when requested or within implementation and review their diff. Never weaken levels or add suppressions merely to turn the gate green.

Do not run unrelated auto-fixes. Never weaken levels or add suppressions, baselines, or broad exclusions merely to turn the gate green.

## Output

- **PASS:** every required check ran and succeeded; no blocking defect or unresolved required gap remains.
- **CONDITIONAL:** executed checks passed, but a required check could not run for a documented environmental reason, or a clearly pre-existing non-regression needs an explicit owner decision. Never use this state for an introduced failure.
- **FAIL:** any required check failed, an introduced defect remains, or evidence is insufficient because required checks were skipped without a valid environmental blocker.

List each check, result, command or method, and concise evidence. Classify failures as introduced, pre-existing, environment/tooling, or not executed. Never report `PASS` when a required check failed or was skipped.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
