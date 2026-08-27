---
name: wordpress-code-review
description: Review WordPress plugin changes for concrete correctness, regressions, compatibility, security, performance, and maintainability defects. Use for code or pull-request review; not ordinary implementation merely touching WordPress.
---

# WordPress Code Review

Read the diff and enough surrounding code to trace hooks, callers, input, data access, rendering, persistence, and cleanup. Repository instructions and configured tools define the local contract.

Prioritize runtime/data-loss/security defects; lifecycle, compatibility, multisite, upgrade/uninstall, and public-contract regressions; query/pagination/cache/asset regressions; then tool-demonstrated violations. Check capabilities and object access, nonce purpose, unslash/sanitize/validate order, contextual escaping, prepared SQL and LIKE handling, trusted identifiers, i18n, hook timing, REST/AJAX shapes, bounded queries, invalidation, and enqueue scope.

Each finding needs a tight line range, triggering scenario, impact, and scoped correction. Avoid speculative style findings. Separate introduced defects from pre-existing debt. If none remain, say so and list verification gaps.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
