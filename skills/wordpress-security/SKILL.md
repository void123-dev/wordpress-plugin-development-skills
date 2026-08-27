---
name: wordpress-security
description: Audit or harden a WordPress plugin across authorization, CSRF, input handling, output encoding, SQL, AJAX/REST, files, secrets, caching, and data exposure. Use when a security assessment or remediation is explicitly requested, not for routine feature work.
---

# WordPress Plugin Security

## Workflow

1. Define scope, actors, entry points, protected data/objects, trust boundaries, and state changes.
2. Trace untrusted values through authorization, normalization, storage/query execution, caching, and output.
3. Test plausible abuse scenarios and distinguish exploitable defects from defense-in-depth.
4. Apply scoped hardening only when remediation is requested.
5. Verify affected behavior and report findings, fixes, and untested boundaries.

- Check endpoint and object-level capabilities. Prefer capabilities over roles. Nonces verify intent/session context, not permission.
- Require nonces for state changes and authenticated AJAX; do not use them as an authorization substitute.
- Unslash, type-sanitize, validate ranges/enums/relationships, then reject invalid input before business logic.
- Escape late by context; use deliberate `wp_kses()` allowlists for rich HTML and safe JSON/DOM construction for JavaScript.
- Prefer WP data APIs. Prepare SQL values, escape LIKE input before wildcards, and allowlist identifiers/order fragments.
- Prevent unauthorized discovery; dimension caches by permission/site/user when output varies.
- Validate uploads, paths, redirects, outbound URLs, and deserialization; never log secrets/nonces/credentials.

## Output

For each issue report severity, location, exploit preconditions, affected boundary, impact, minimal remediation, and confidence. Explicitly distinguish demonstrated exploitability, plausible risk, and defense-in-depth. State when no actionable issue is found and list untested boundaries.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
