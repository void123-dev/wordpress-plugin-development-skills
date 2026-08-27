# Admin Search Everywhere security boundaries

> **Snapshot warning:** Verify this snapshot against the target repository before relying on versions, supported runtimes, commands, tests, file layout, or tool levels. Prefer current repository instructions, plugin metadata, Composer configuration, and executable quality-tool configuration over this prose.

- `is_admin()` is not authorization; preserve centralized access at page, search-box, asset, and AJAX boundaries.
- AJAX verifies configured nonce and access before search execution.
- Add fields through SearchRequestNormalizer with unslashing, type sanitation, allowlists, and length/range validation.
- Direct post-meta SQL needs prepared values, escaped LIKE input, controlled fragments, and bounded limits.
- Search is a discovery surface: check post/media/comment/meta visibility, especially if non-admin roles become allowed.
- Templates escape late. Search-box JS creates HTML strings from AJAX data; validate URL schemes as well as escaping characters.
- Future permission-varying results need authorization-relevant cache dimensions or per-caller filtering.
- Preserve prepared transient cleanup and balanced `switch_to_blog()`/`restore_current_blog()`.
