---
name: wordpress-performance
description: Profile or optimize WordPress plugin queries, caching, hooks, assets, and bounded work while preserving behavior and invalidation correctness. Use when performance investigation or measurable optimization is requested, not for generic implementation or review.
---

# WordPress Plugin Performance

## Workflow

1. Inspect the affected execution path, data scale, cache state, and existing instrumentation.
2. Establish a repeatable baseline and isolate database, PHP, object-cache, network, or browser cost.
3. Select the smallest optimization that preserves semantics and authorization.
4. Measure comparable cold/warm and representative workloads after the change.
5. Report evidence, tradeoffs, cache/invalidation effects, and uncertainty.

- Reduce unbounded results, N+1 lookups, duplicate queries, expensive hooks, and global asset loading.
- Keep deterministic pagination and cap user-controlled sizes; do not load-all-and-slice.
- Tune query fields/cache priming only after checking downstream access.
- Cache stable reusable results only. Keys include every semantic, site/locale/user/permission, and schema/version dimension affecting output.
- Define mutation coverage, staleness, TTL fallback, multisite scope, and stampede risk. Never leak permission-varying results through shared caches.
- Measure cold/warm behavior and report workload, environment, before/after values, and uncertainty.

## Output

Return the measured bottleneck, baseline, change, comparable result, behavior-preservation evidence, and remaining risks. If measurement is unavailable, label recommendations as hypotheses rather than confirmed improvements.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
