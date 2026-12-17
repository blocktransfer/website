# Blog migration triage

[Issue #6](https://github.com/blocktransfer/website/issues/6) requests review of a WordPress export stored outside this repository. This branch does not import that export, examine private drafts, copy attachments or delete published pages.

Run `python3 scripts/list-existing-blog-posts.py` to list the public article URLs present in this checkout, without reading their bodies or the legacy XML. Use that URL list to avoid replacing a live post with a duplicate during an approved import. Treat the WordPress export as confidential and review it on the owner's machine or in an authorized staging location. Export only a minimal draft decision list for review, using IDs/slugs rather than content for unpublished entries.

- **Keep:** already public at the correct URL. Leave it alone.
- **Migrate:** source and copyright permission confirmed and publication approved. Preview the article, dates, links and images; retain the original URL or stage a verified redirect.
- **Archive privately:** unpublished, not cleared, or internal. Keep it outside this public repo and static build.
- **Delete:** only after owner approves the individual record and confirms a backup and any retention constraints. Deletion is separate from code review.

Before publishing, verify asset usage rights and redact unpublished personal data, credentials and internal comments. Do not associate a bulk import with production until the reviewed allowlist and redirects pass the staging check. The unsupplied export and individual disposition approvals are still needed.
