# WordPress Plugin Development Skills

Reusable Codex/ChatGPT Skills for developing, reviewing, securing, profiling, and validating WordPress plugins.

The repository combines universal WordPress and PHP engineering guidance with optional project-specific references based on the architecture of [Admin Search Everywhere](https://github.com/void123-dev/admin-search-everywhere).

## Included Skills

| Skill | Purpose |
| --- | --- |
| `wordpress-plugin-development` | Implement and refactor WordPress plugins while preserving lifecycle, compatibility, public contracts, and cleanup behavior. |
| `wordpress-code-review` | Review plugin changes for concrete correctness, compatibility, security, performance, and maintainability defects. |
| `wordpress-performance` | Profile and optimize queries, caching, hooks, assets, pagination, and bounded work. |
| `wordpress-security` | Audit authorization, CSRF protection, input handling, output encoding, SQL, AJAX/REST, caching, and data exposure. |
| `php-quality-gate` | Run and interpret syntax, coding standards, compatibility, static analysis, tests, and packaging checks. |

## Design

Each Skill keeps universal guidance in `SKILL.md`. Project-specific conventions live in:

```text
references/admin-search-everywhere.md
```

This separation prevents one plugin's names and architecture from becoming universal WordPress rules.

The guidance follows WordPress Coding Standards and modern PHP practices. Generated developer comments and docblocks are expected to be written in English.

## Installation

Copy one or more directories from `skills/` into your Codex Skills directory:

```text
~/.codex/skills/
```

Example:

```bash
cp -R skills/wordpress-plugin-development ~/.codex/skills/
```

Restart or open a new Codex task so the installed Skills are discovered.

## Usage

Skills can be selected automatically from their descriptions or invoked explicitly:

```text
$wordpress-plugin-development
$wordpress-code-review
$wordpress-performance
$wordpress-security
$php-quality-gate
```

Project-specific references are loaded only when working on Admin Search Everywhere or when explicitly relevant.

## Repository Structure

```text
skills/
├── php-quality-gate/
├── wordpress-code-review/
├── wordpress-performance/
├── wordpress-plugin-development/
└── wordpress-security/
```

Every directory contains a required `SKILL.md` and its focused references.

## Contributing

Keep Skills concise and decision-oriented:

- Do not duplicate generic knowledge the coding agent already has.
- Put conditional or project-specific detail in `references/`.
- Preserve user intent and authorization boundaries.
- Avoid broad suppressions, compatibility exclusions, or advice that merely makes quality tools green.
- Validate changed Skills with Codex's `quick_validate.py` utility when available.

Issues and pull requests are welcome.

## License

[MIT](LICENSE)
