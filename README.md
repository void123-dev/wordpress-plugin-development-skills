# WordPress Plugin Development Skills

Reusable Agent Skills for developing, reviewing, securing, profiling, and validating WordPress plugins.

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

## Installation and usage

### Codex

Copy one or more directories from `skills/` into your Codex Skills directory:

```text
~/.codex/skills/
```

Example:

```bash
cp -R skills/wordpress-plugin-development ~/.codex/skills/
```

Restart or open a new Codex task so the installed Skills are discovered.

Codex can select installed Skills automatically from their descriptions or invoke one explicitly:

```text
$wordpress-plugin-development
$wordpress-code-review
$wordpress-performance
$wordpress-security
$php-quality-gate
```

Project-specific references are loaded only when working on Admin Search Everywhere or when explicitly relevant.

### ChatGPT

Copying files into `~/.codex/skills/` does not install them in ChatGPT. In an eligible ChatGPT workspace, open **Plugins → Skills**, choose **Create → Upload from your computer**, and upload the Skill you want to install. Availability and sharing depend on plan, workspace settings, role, and supported surface. See OpenAI's [Skills in ChatGPT](https://help.openai.com/en/articles/20001066) documentation.

Plugins can package Skills with apps and app templates, but this repository currently distributes standalone Skills rather than a ChatGPT Plugin package.

### Other compatible agents

The repository follows the folder-based Agent Skills format: each Skill has YAML frontmatter in `SKILL.md` plus optional references. Other agents may be able to consume this structure, but installation and invocation are implementation-specific; consult that agent's documentation.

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

## Validation

Run the dependency-free repository validator:

```bash
python3 scripts/validate_repository.py
```

It checks required Skills, frontmatter, unique names, folder/name consistency, local Markdown links, referenced files, snapshot warnings, and obvious project-specific leakage.

## Contributing

Keep Skills concise and decision-oriented:

- Do not duplicate generic knowledge the coding agent already has.
- Put conditional or project-specific detail in `references/`.
- Preserve user intent and authorization boundaries.
- Avoid broad suppressions, compatibility exclusions, or advice that merely makes quality tools green.
- Run `python3 scripts/validate_repository.py`.
- Validate changed Skills with Codex's `quick_validate.py` utility when available.

Issues and pull requests are welcome.

## License

[MIT](LICENSE)
