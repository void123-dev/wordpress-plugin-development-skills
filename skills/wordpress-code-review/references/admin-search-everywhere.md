# Admin Search Everywhere review map

> **Snapshot warning:** Verify this snapshot against the target repository before relying on versions, supported runtimes, commands, tests, file layout, or tool levels. Prefer current repository instructions, plugin metadata, Composer configuration, and executable quality-tool configuration over this prose.

- Trace page/AJAX → normalizer → service → DB worker → template/JSON/JS.
- Verify centralized access on every UI/endpoint boundary and nonce on AJAX.
- New filter/scope: allowlist, normalization, count/item parity, pagination/totals, cache key/invalidation, labels, controls, JS visibility.
- Audit post-meta SQL preparation, LIKE escaping, controlled fragments, limits, and per-object discoverability.
- Review `lspd_search_` transients, cache version, multisite cleanup, screen assets, localized URLs, and client HTML/URL safety.
- Contract: PHP 8.2+, WP 6.0+, WPCS/PHPCompatibilityWP, PHPStan level 5; no automated suite.
- Treat unrelated framework/autoload/container/`LSPD_` renaming as scope expansion.
