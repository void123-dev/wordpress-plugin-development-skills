# Admin Search Everywhere performance model

- Preserve bounded single-scope, sequential all-scope, and top-results modes in SearchService.
- Cache keys include mode, normalized term, recursively sorted filters, page, per-page, and version; extend for new semantic inputs.
- New searchable sources need invalidation hooks. Keep count/item predicates equivalent and avoid full cross-scope loads.
- Revisit disabled meta/term cache priming only when downstream access justifies it.
- Profile thumbnail/permalink mapping, taxonomy enumeration, author resolution, broad meta LIKE, repeated totals, and deep pages.
- Benchmark cold/warm cache, selective/broad terms, single/all scopes, first/deep pages, and realistic data size.
- Keep admin-page assets screen-specific and global authorized search assets minimal.
