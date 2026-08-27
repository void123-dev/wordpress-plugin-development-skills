---
name: wordpress-plugin-development
description: Implement and refactor WordPress plugins while preserving lifecycle integration, compatibility, public contracts, persistence cleanup, and repository architecture. Use for feature work or maintenance; use focused review, security, performance, or quality-gate skills when those are primary.
---

# WordPress Plugin Development

Inspect repository instructions, bootstrap, tool configuration, call sites, and tests before editing. Executable configuration and plugin headers outweigh stale prose.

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

Review the scoped diff; syntax-check changed PHP; run configured lint, static analysis, tests, and focused WordPress verification. Report checks not run and never hide failures with broad exclusions/baselines.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
