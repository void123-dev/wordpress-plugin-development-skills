---
name: wordpress-performance
description: Profile and optimize WordPress plugin queries, caching, hooks, assets, and bounded work while preserving behavior and invalidation correctness. Use for performance investigations or optimization, not generic review.
---

# WordPress Plugin Performance

Establish a repeatable baseline and identify database, PHP, object-cache, network, or browser cost before changing code.

- Reduce unbounded results, N+1 lookups, duplicate queries, expensive hooks, and global asset loading.
- Keep deterministic pagination and cap user-controlled sizes; do not load-all-and-slice.
- Tune query fields/cache priming only after checking downstream access.
- Cache stable reusable results only. Keys include every semantic, site/locale/user/permission, and schema/version dimension affecting output.
- Define mutation coverage, staleness, TTL fallback, multisite scope, and stampede risk. Never leak permission-varying results through shared caches.
- Measure cold/warm behavior and report workload, environment, before/after values, and uncertainty.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
