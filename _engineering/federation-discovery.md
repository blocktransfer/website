# Verify Stellar federation discovery without redirects

[Issue #11](https://github.com/blocktransfer/website/issues/11). This static-site branch gives the SEP-1 path explicit response headers on hosts that consume this repository's `_headers` file. The existing tracked TOMLs use exact entries to avoid duplicate matches across hosting implementations; list a new public TOML explicitly when adding one. A header rule does not override a DNS, registrar or CDN hostname redirect.

Follow the home domain actually used by the account or federation address. [SEP-1](https://github.com/stellar/stellar-protocol/blob/265d64edc87627707941a31bd12798b7fdeb47d1/ecosystem/sep-0001.md) defines the well-known discovery path; [SEP-2](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0002.md) uses the declared federation server. Do not rewrite the domain embedded in an address, nor test with a real account identifier. The root host and any explicitly supported alternative should return the discovery document directly. Marketing canonicalization should exclude this pathname and other approved `/.well-known/` routes before redirect rules run.

After publishing to an approved staging origin, capture a GET response without following 3xx redirects:

```sh
curl --silent --show-error --max-time 15 \
  --dump-header headers.txt --output stellar.toml \
  https://<approved-staging-host>/.well-known/stellar.toml
python3 -c 'import tomllib; a=tomllib.load(open("stellar.toml","rb")); assert a.get("FEDERATION_SERVER")'
```

Require HTTPS 200, no redirect, `text/plain`, `Access-Control-Allow-Origin: *`, a parsable TOML response and the approved federation endpoint. On the approved staging endpoint, use a synthetic test identifier to check resolution. If the registrar performs unconditional redirects, a route exception there (or direct hosting for the root hostname) is required; this repository cannot set it. Do not change DNS, federation state, or production from a branch-only review.
