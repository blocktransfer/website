# Website migration sequence

[Issue #5](https://github.com/blocktransfer/website/issues/5) is an umbrella for several independent changes. This plan changes no hosting, nameservers, redirect or public material.

1. Inventory only current public site routes, feeds and assets. Identify an owner, current public URL, source of truth, staging target, and rollback copy for each. Do not ingest unpublished exports or team materials.
2. Separate marketing/site templates from approved issuer/security disclosures. Preserve existing public link paths and status codes while changing a content source behind the scenes. Treat SEP-1/federation delivery as a protocol dependency, not a marketing redirect.
3. Move one explicitly approved, low-risk public section into staging first. Compare page routes, canonical URLs, RSS, internal links, asset licenses, headers, and download checksums before release. Keep the existing site's last known-good build available.
4. For each migration, require source owner review, local tests, staging verification and a separately authorized production rollout. Verify externally from a fresh client before retiring anything. Stop or roll back on broken links, changed required headers, or unexpected publication.

The website retains its current domain, published documents, deployment and licenses. Decisions about nonpublic team content, blog exports and new hosts belong to their own gated work.
