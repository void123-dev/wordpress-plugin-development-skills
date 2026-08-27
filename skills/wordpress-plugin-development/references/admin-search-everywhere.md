# Admin Search Everywhere guidance

Project-specific; do not apply these identifiers elsewhere.

> **Snapshot warning:** Verify this snapshot against the target repository before relying on versions, supported runtimes, commands, tests, file layout, or tool levels. Prefer current repository instructions, plugin metadata, Composer configuration, and executable quality-tool configuration over this prose.

- `void123-dev/admin-search-everywhere`; package `alexim/advanced-admin-search`; namespace `Alexim\AdminSearchEverywhere`; text domain `admin-search-everywhere`; plugin 0.9.5-alpha; WP 6.0+; PHP 8.2+; admin-only.
- Preserve explicit bootstrap loading, `LSPD_` classes, singleton modules, and idempotent `init()`; no autoloader/container/framework migration unless requested.
- Preserve pipeline: AdminPage/AjaxController → SearchRequestNormalizer → SearchService → DbWorker → templates or JSON.
- Centralize access in `LSPD_PluginConfig::current_user_can_access()`; assets in AssetRegistrar; presentation preparation in classes; escaping in templates.
- New search inputs must affect stable cache keys; new searchable mutations need cache-version invalidation. Persistent additions need multisite uninstall cleanup.
- Keep plugin headers, readme, Composer, PHPCS, PHPStan, wp-env, and AGENTS synchronized.
- Run `composer lint`, `composer analyse` (fallback `vendor/bin/phpstan analyse --debug --no-progress` for socket failure), PHP syntax, and focused wp-env checks. No automated tests exist.
- Known drift: Plugin URI names `luckytrends/...` while Git remote is `void123-dev/...`; readme calls configured quality tooling future work.
