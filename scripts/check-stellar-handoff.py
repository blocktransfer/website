#!/usr/bin/env python3
"""Check a local staged SEP-1 candidate against an approved baseline."""
import argparse
import pathlib
import tomllib

STATUSES = {"live", "dead", "test", "private"}


def split(document):
    organization = {key: value for key, value in document.items() if key != "CURRENCIES"}
    assets = {}
    currencies = document.get("CURRENCIES")
    if not isinstance(currencies, list) or not currencies:
        raise ValueError("missing currency records")
    for asset in currencies:
        code, issuer = asset.get("code"), asset.get("issuer")
        if not isinstance(code, str) or not code or not isinstance(issuer, str) or not issuer:
            raise ValueError("currency lacks code or issuer")
        if (code, issuer) in assets:
            raise ValueError("duplicate issuer and currency code")
        if asset.get("status") not in STATUSES:
            raise ValueError("missing or invalid SEP-1 status")
        assets[(code, issuer)] = asset
    return organization, assets


def compare(baseline, candidate):
    baseline_org, baseline_assets = split(baseline)
    candidate_org, candidate_assets = split(candidate)
    added = len(candidate_assets.keys() - baseline_assets.keys())
    removed = len(baseline_assets.keys() - candidate_assets.keys())
    modified = sum(candidate_assets[key] != baseline_assets[key]
                   for key in baseline_assets.keys() & candidate_assets.keys())
    return dict(organizationChanged=baseline_org != candidate_org, added=added,
                removed=removed, modified=modified)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=pathlib.Path)
    parser.add_argument("--baseline", type=pathlib.Path,
                        default=pathlib.Path(__file__).resolve().parents[1] / ".well-known/stellar.toml")
    inputs = parser.parse_args()
    try:
        with inputs.baseline.open("rb") as fh:
            baseline = tomllib.load(fh)
        with inputs.candidate.open("rb") as fh:
            candidate = tomllib.load(fh)
        differences = compare(baseline, candidate)
    except (OSError, tomllib.TOMLDecodeError, AttributeError, TypeError):
        parser.exit(2, "Invalid input: expected readable SEP-1 TOML.\n")
    except ValueError as error:
        parser.exit(2, f"Invalid input: {error}.\n")
    print(" ".join(f"{key}={value}" for key, value in differences.items()))
    return int(any(differences.values()))


if __name__ == "__main__":
    raise SystemExit(main())
