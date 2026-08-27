---
name: wordpress-security
description: Audit or harden WordPress plugins across authorization, CSRF, input handling, output encoding, SQL, AJAX/REST, files, secrets, caching, and data exposure. Use when security is primary; do not widen ordinary feature work into a full audit.
---

# WordPress Plugin Security

Model actors, entry points, protected data/objects, trust boundaries, and state changes. Trace external values to sinks.

- Check endpoint and object-level capabilities. Prefer capabilities over roles. Nonces verify intent/session context, not permission.
- Require nonces for state changes and authenticated AJAX; do not use them as an authorization substitute.
- Unslash, type-sanitize, validate ranges/enums/relationships, then reject invalid input before business logic.
- Escape late by context; use deliberate `wp_kses()` allowlists for rich HTML and safe JSON/DOM construction for JavaScript.
- Prefer WP data APIs. Prepare SQL values, escape LIKE input before wildcards, and allowlist identifiers/order fragments.
- Prevent unauthorized discovery; dimension caches by permission/site/user when output varies.
- Validate uploads, paths, redirects, outbound URLs, and deserialization; never log secrets/nonces/credentials.

Report exploit preconditions, boundary, impact, confidence, and minimal remediation; distinguish defense-in-depth from demonstrated exploitability.

For Admin Search Everywhere, read [references/admin-search-everywhere.md](references/admin-search-everywhere.md).
