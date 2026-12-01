pyenv: cannot rehash: /Users/eaojnr/.pyenv/shims isn't writable
# Repository inventory and reconciliation

The inventory is a generated projection for the OpenDEA portal. It is not an
alternative authority for architecture semantics or catalog content.

## Inputs and authority

- Discovery source: technehub-labs/dea-web-viewer/public/data/entity-graph.json
- Catalog identity, allocation and lifecycle: each owning repository's metamodel-pointer.yaml
- Repository existence and default branch: GitHub organisation repository metadata
- Root-model allocation version and metamodel version: separate fields from the owning pointer
- Viewer root-model pin and metamodel version: source graph metadata

The generator scans all public dea-catalog-* repositories in the technehub-labs
organisation for pointer declarations. Explicit canonical and legacy names
are used to resolve repository aliases, including pending transfers.

## Outputs

- data/reconciliation/repository-inventory.json
- data/reconciliation/repository-reconciliation.md

Each catalog record preserves graph entity identity, catalog-owned lifecycle
fields, root-model allocation version, metamodel version, pointer source SHA,
repository metadata and discrepancy classification. Source records identify
the repository, path, ref, blob SHA, URL and read/parse status. Missing pointer
files and invalid YAML are retained as explicit source records instead of being
dropped from the scan. A failed request other than a not-found response aborts
generation; it is never converted into an empty or successful inventory.

## Status semantics

- unknown: no identity discrepancy was observed, but semantic conformance has not been run.
- warning: a known discrepancy exists and must be displayed with qualification.
- blocked: the canonical repository, pointer or entity allocation could not be established. Missing pointer files and malformed pointers have distinct issue codes.

The summary exposes `allocation_pin_matches_viewer`,
`allocation_pin_differs_from_viewer` and
`allocation_pin_comparisons_unavailable`; unavailable comparisons are not
counted as matches or mismatches. Pin comparisons strip only an optional
leading `v`; missing pins remain unavailable. The generator deliberately does not emit
verified or claim semantic conformance.
That requires the owning repository's validator and evidence for the exact refs
being consumed.

## Run locally

Requires Python 3.10+ and PyYAML.

    python -m pip install PyYAML==6.0.2
    GITHUB_TOKEN=... python tools/reconcile_repositories.py

A GitHub Actions workflow refreshes the outputs weekly and on manual dispatch.
The workflow uses GITHUB_TOKEN for public GitHub API access and commits output
only when it changes.

## Safety boundary

This process is read-only against upstream repositories. It does not change
root-model allocations, catalog pointers, repository names, release tags or
catalog records. Upstream remediation remains governed by the owning repository.
