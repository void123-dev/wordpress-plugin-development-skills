# Admin Search Everywhere quality gate

> **Snapshot warning:** Verify this snapshot against the target repository before relying on versions, supported runtimes, commands, tests, file layout, or tool levels. Prefer current repository instructions, plugin metadata, Composer configuration, and executable quality-tool configuration over this prose.

- PHP >=8.2; WP >=6.0.
- PHPCS: WordPress-Core, WordPress-Extra, PHPCompatibilityWP; testVersion 8.2-; WP minimum 6.0; configured naming/file/Yoda exceptions are local policy.
- PHPStan level 5 with phpstan-wordpress; bootstrap, Includes, Templates, and uninstall covered; `treatPhpDocTypesAsCertain=false`.
- Commands: `composer lint`, `composer lint:fix`, `composer analyse`, `composer quality`. Socket fallback: `vendor/bin/phpstan analyse --debug --no-progress`.
- Syntax-check changed PHP. No automated tests exist; record focused wp-env checks rather than saying tests passed.
- Check package excludes caches, IDE state, secrets, and dev-only artifacts.
- Metadata changes stay consistent across header, readme, Composer, PHPCS, PHPStan, wp-env, and AGENTS.
- Report overall PASS/CONDITIONAL/FAIL, each command, introduced vs pre-existing failures, manual checks, and omissions.
