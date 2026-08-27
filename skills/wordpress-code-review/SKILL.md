---
name: wordpress-code-review
description: Review a WordPress plugin diff, pull request, or release candidate for actionable correctness, compatibility, security, performance, and maintainability defects. Use when review is the requested deliverable, not for implementing ordinary feature changes.
---

# WordPress Code Review

## Workflow

1. Read repository instructions, the scoped diff, and relevant executable configuration.
2. Identify affected entry points, hooks, call sites, persistence, and cleanup paths.
3. Trace input → authorization → normalization → query/state change → output.
4. Check lifecycle timing, compatibility, multisite behavior, and public contracts.
5. Check security boundaries, queries, caching, pagination, hooks, and assets.
6. Run or inspect relevant quality tooling when available.
7. Report actionable findings only, ordered by severity.

Repository instructions and configured tools define the local contract.

Prioritize runtime/data-loss/security defects; lifecycle, compatibility, multisite, upgrade/uninstall, and public-contract regressions; query/pagination/cache/asset regressions; then tool-demonstrated violations. Check capabilities and object access, nonce purpose, unslash/sanitize/validate order, contextual escaping, prepared SQL and LIKE handling, trusted identifiers, i18n, hook timing, REST/AJAX shapes, bounded queries, invalidation, and enqueue scope.

## Output

For each finding return:

- **Severity:** Critical, High, Medium, or Low.
- **Location:** file and tight line range.
- **Scenario:** concrete conditions that trigger the defect.
- **Impact:** observable consequence.
- **Recommended fix:** smallest safe correction.
- **Confidence:** High, Medium, or Low.

Avoid speculative findings and style-only noise. Separate introduced defects from pre-existing debt. If no actionable defects are found, say so explicitly and report verification gaps.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
