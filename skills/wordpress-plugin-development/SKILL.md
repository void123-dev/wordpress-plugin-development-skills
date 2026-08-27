---
name: wordpress-plugin-development
description: Implement or refactor WordPress plugin features while preserving lifecycle integration, compatibility, public contracts, persistence cleanup, and repository architecture. Use for requested code changes; use the focused review, performance, security, or quality-gate Skill when that is the primary task.
---

# WordPress Plugin Development

## Workflow

1. Inspect repository instructions, bootstrap, executable configuration, affected call sites, and tests.
2. Analyze lifecycle, compatibility, public contracts, data flow, persistence, caching, and cleanup affected by the request.
3. Implement the smallest coherent change within the existing architecture.
4. Verify the diff with applicable syntax, lint, static-analysis, test, and focused WordPress checks.
5. Report changed behavior, compatibility impact, checks run, failures, and remaining gaps.

Executable configuration and plugin headers outweigh stale prose.

- Preserve supported WordPress/PHP versions unless explicitly changing them; synchronize headers, Composer, compatibility tooling, and docs.
- Extend existing architecture and hook lifecycle. Avoid frameworks, containers, autoload migrations, or broad renames without an architectural request.
- Prefer WordPress APIs; prefix global identifiers. Keep repeated initialization idempotent where established.
- At request boundaries: unslash, type-sanitize, validate/allowlist, authorize, then pass normalized data inward. Nonces do not replace capabilities.
- Escape late for the exact output context; keep user-facing strings translatable.
- Prepare SQL values; use `$wpdb->esc_like()` before LIKE wildcards; allow SQL identifiers/fragments only from controlled allowlists.
- Bound queries and preserve pagination. Design cache keys and invalidation with the feature.
- Preserve public hooks, stored formats, routes, actions, names, and signatures unless a breaking change is authorized.
- Add migrations when needed and single-site/multisite uninstall cleanup for persistent state.
- Follow configured WordPress Coding Standards. Code comments/docblocks must be English and explain only intent or constraints.

## Output

Return a concise implementation summary, important files changed, compatibility or migration notes, and an evidence-based verification report. Explicitly identify checks not run. Never hide failures with broad exclusions or baselines.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
