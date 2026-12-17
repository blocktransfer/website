# Issuer-owned SEP-1 metadata: delivery handoff

[Issue #23](https://github.com/blocktransfer/website/issues/23) separates the source of issuer metadata from the website that currently serves it. This branch makes no live source, on-chain, DNS, route or TOML changes.

## Ownership and discovery

Store issuer and asset records in the IssuerLink/issuers.info system, with approval and audit history scoped to issuer data. Keep organization's (non-issuer) discovery metadata owned by the website. Match each asset on exact `issuer` plus `code`; don't use ticker alone. Materialize the public SEP-1 representation with a reviewed schema, approved fields only, and deterministic escaping. An explicit issuer field proposal such as `transfer_agent = "blocktransfer.com"` should be documented as a TAD3 extension, not labeled a SEP-1 field. Decide issuer versus asset scope, identifier verification, and backward compatibility before enabling it. Keep signer-based relationship discovery a corroborating, independently verified input, not an automatic write.

[SEP-1](https://github.com/stellar/stellar-protocol/blob/265d64edc87627707941a31bd12798b7fdeb47d1/ecosystem/sep-0001.md#L34-L41) expects discovery at the issuer account's home domain. The safest first cut is to keep the existing URL a direct HTTPS response and change only the issuer-data build input. Do not use a public cross-host redirect as a migration mechanism. A longer-term per-issuer home domain must be coordinated with the issuer and verified on-chain before changing any discovery URL. Keep organization and federation fields on their current host independently of issuer replatforming. The generated TOML's [SEP-1 status](https://github.com/stellar/stellar-protocol/blob/265d64edc87627707941a31bd12798b7fdeb47d1/ecosystem/sep-0001.md#L147-L164) must reflect the approved issuer record; the rich `info_href` link is not a substitute for it.

## Source baseline warning

The checked-in document parses, but has four asset declarations for only three distinct (issuer, code) pairs. One pair has both `dead` and `live` declarations. The shadow comparator rejects the existing conflict rather than choosing a status or silently deduplicating. The metadata owner must determine whether the declarations intentionally represent different records, choose the authoritative lifecycle state or a verified distinct key, and approve a reviewed baseline before any cutover. Neither entry was changed here.

## Shadow delivery and cutover gates

1. Export one versioned candidate into a private staging checkout from a read-only publishing service identity. Preserve the current reviewed disclosure as the comparison baseline. Keep organization keys intact and prevent additional private keys or records from entering the site.
2. Run `python3 scripts/check-stellar-handoff.py path/to/candidate.toml`. This deliberately makes the first comparison exact at the data level, ignoring only table order/formatting, and catches a missing or duplicate asset, removal of existing fields, state drift, and unintended organization changes. It prints no record values. Any intentional change needs its own issuer/compliance sign-off and a revised reviewed baseline.
3. Deploy the candidate to an isolated staging route only after input approval. Probe the exact well-known URL without following redirects. Check direct HTTPS 200, a plain-text content type, readable CORS, agreed status values and no proxy-generated HTML. Compare federation endpoint, public wallets and client behavior between the static and candidate response before release.
4. Once the issuer-data and website owners approve, replace the build input atomically and retain the previous approved artifact for rollback. Define issuer update triggers, alert on stale generation, and require human approval for missing records or a schema change. Reversing the cutover restores the previous artifact at the same URL, not a marketing redirect.

No account home domain, issuer credentials, transfer-agent declaration, live status, DNS, or production deployment was changed. Issuers.info's exporter, staging authentication and owner approvals remain prerequisites.
