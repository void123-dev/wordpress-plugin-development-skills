# Repository instructions

Maintain this repository as a small collection of focused, reusable Agent Skills.

- Keep each `SKILL.md` concise, operational, and decision-oriented. Prefer workflows, decision rules, output contracts, and verification instructions over API documentation.
- Preserve the five-Skill separation. Avoid unnecessary duplication and do not merge specialized review, performance, security, or quality-gate guidance into the implementation Skill.
- Keep universal guidance in `SKILL.md`; keep project-specific facts and identifiers under `references/`.
- Make every frontmatter `description` precise about when the Skill should and should not trigger.
- Do not weaken validation, compatibility checks, analysis levels, or security rules merely to make checks pass.
- Before finishing, validate YAML frontmatter, unique names, required files, internal Markdown links, and referenced files.
- Check that project-specific versions, class names, repository structure, and commands did not leak into universal Skills.
- Review the complete diff for scope, duplication, broken links, generated files, credentials, and unrelated changes.
- Run `python3 scripts/validate_repository.py` and, when available, Codex's `quick_validate.py` for every changed Skill.
