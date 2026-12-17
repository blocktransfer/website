# Team materials site: deployment recommendation

[Issue #12](https://github.com/blocktransfer/website/issues/12). Evaluate publishing boundaries before choosing a hostname or hosting owner. This note does not republish source attachments, internal content, payment designs or organizational decisions.

Compare a company-owned site with a distinct DRS-controlled site. A company-owned route makes ownership and published operator policies easier to identify; DRS is appropriate only for materials its governance accepts and has explicit rights to publish. Neither location should serve nonpublic work or personally identifiable information. A domain name is not an access control, and `robots.txt` is not a confidentiality boundary.

Recommendation for the first stage: keep private drafts in a verified access-controlled workspace. Export an approved allowlist of public, non-sensitive policy pages into an isolated preview detached from internal storage, not a mirror of the team repository. Record public page owner, approval source, review date/version and retraction procedure. Assess publisher authority, attribution rules, hosting ownership, incident handling, and whether the disclosure needs an immutable public history before selecting a production destination.

Staging gates: validate anonymous access is limited to approved public pages, no source/media or secrets leak into the publish artifact, links and ownership attribution work, and rollback is documented. Production domain, owner and scope especially for anything touching regulatory or payment responsibilities require explicit decisions outside this branch.
