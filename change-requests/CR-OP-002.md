# CR-OP-002 — Repository and Publication Provenance Reconciliation

- **Status:** Proposed for review
- **Type:** Portfolio inventory, dependency reconciliation and publication integrity
- **Target repository:** `OpenDEA/opendea.github.io`
- **Depends on:** CR-OP-001 (merged)
- **Date:** 2026-12-01

## 1. Purpose

Establish a verified, machine-readable inventory of the repositories and published artefacts that the OpenDEA portal will represent.

CR-OP-001 establishes the portal's authority boundaries and requires repository-backed content, version provenance and visible drift state. The first follow-on reconnaissance shows that a portal built directly from the current viewer graph or manually maintained repository list would reproduce existing inconsistencies.

This CR defines the reconciliation work required before implementing portfolio status, catalog discovery and repository-backed pages.

## 2. Current baseline

The current viewer graph at `technehub-labs/dea-web-viewer/public/data/entity-graph.json` reports:

- metamodel version: `1.0.0`
- root architecture repository: `technehub-labs/dea-architecture-framework`
- root-model pin: `v0.9.1`
- 81 entities
- 118 relationships
- 48 distinct catalog repository references

The current OpenDEA site repository still describes itself as a DEA Web Viewer UX plan and design prototype. Its README also states 81 entities and 135 relationships, which differs from the current graph's 118 relationships. These counts must not be copied into a portal status view without identifying their source artefact and freshness.

The root architecture repository's `VERSION` and `model/opendeam-model.yaml` declare `0.9.1`, while its README badge advertises `v0.8.0-alpha`.

## 3. Reconciliation observations

The following observations are preliminary samples, not a completed audit of all 48 catalog references.

| Repository / reference | Observed pointer or source state | Reconciliation concern |
|---|---|---|
| `dea-catalog-business-capabilities` | Catalog version 1.0.0; allocation `v0.2.1`; populated | Consumer allocation pin is substantially older than viewer root pin v0.9.1 |
| `dea-catalog-patterns` | Allocation `v0.8.0` | Consumer allocation pin differs from viewer root pin |
| `dea-catalog-actors` | Allocation `v0.2.1`; draft conformance; scaffold catalog | Distinguish repository existence from catalog readiness |
| `dea-catalog-ai-ml-models` | Allocation `v0.8.0`; active catalog | Verify compatibility against current root model |
| `dea-catalog-information-models` | Allocation `v0.9.0`; active catalog | Verify compatibility and source ref |
| `dea-catalog-information-system-components` | Pointer declares canonical target, but target repository was not found; legacy application-components repository records pending org-admin transfer | Repository identity and transfer state unresolved |
| `dea-catalog-information-system-functions` and `dea-catalog-information-system-integration-interfaces` | Canonical names referenced in graph, but expected repositories were not found in initial lookup | Resolve repository existence, rename or allocation mismatch |
| `dea-catalog-information-system-services` | Pointer declares allocation `v0.7.0`; catalog status populated; notes no rename pending for this entity | Confirm current root-model compatibility and distinguish catalog state from allocation state |
| `dea-catalog-digital-business-service-factory` | Pointer path did not return readable file content in initial lookup | Treat as unverified, not as absent or invalid |

The sampled pointers also demonstrate that top-level catalog metadata and nested `metamodel:` allocation blocks may be consumed by different tooling and can carry distinct versions and status fields. Reconciliation must preserve those meanings rather than flatten them into one generic version or status.

## 4. Required inventory model

The portal must consume a generated repository inventory with one record per declared repository/catalog allocation. The record must preserve source evidence and separate these dimensions:

### 4.1 Identity

- Canonical repository name and URL.
- Declared legacy repository names and URLs, where applicable.
- Repository existence and visibility check result.
- Root-model entity ID and class alias.
- Repository transfer or rename state, with its governing CR reference where declared.

### 4.2 Semantic allocation

- Root-model repository, exact tag/ref and commit SHA used for validation.
- Entity ID, class alias, layer or orthogonal dimension, building block or scope layers.
- Metamodel version and exact metamodel source ref.
- Allocation declaration source path and commit SHA.

### 4.3 Catalog lifecycle and publication

- Catalog status from the catalog-owned metadata.
- Catalog release/version, where declared.
- Conformance status from the relevant validation evidence.
- Published artefact locations and last successful publication/sync time, where available.
- Last observed repository commit and default branch.

### 4.4 Validation and provenance

- Audit timestamp.
- Source repository/path/ref/SHA for every material field.
- Validation rule and result.
- Discrepancy classification and evidence.
- Explicit `unknown` or `not-observed` values where evidence is missing.

The inventory must not infer that a repository is populated because it exists, or that a catalog is conformant because its pointer parses.

## 5. Reconciliation dimensions and outcomes

Each inventory record must be assessed independently across these dimensions:

1. **Identity integrity** — canonical repository exists and agrees with root-model allocation; aliases and transfers are resolved or explicitly recorded.
2. **Root-model alignment** — allocation declaration is compatible with the current authoritative root model, with validation evidence.
3. **Metamodel alignment** — catalog's declared metamodel version and entity identity resolve against the canonical metamodel.
4. **Catalog lifecycle** — proposed, planned, scaffold, existing, populated, deprecated or retired status is taken from the owning authority and not inferred.
5. **Publication integrity** — generated artefacts correspond to a known source ref and are current according to an explicit freshness policy.
6. **Governance traceability** — structural or identity changes link to their CR/ADR and migration evidence.
7. **Portal eligibility** — whether the record can be displayed as verified, displayed with a warning, or withheld from aggregate claims.

Suggested result vocabulary:

- `verified` — all required checks passed with traceable evidence.
- `warning` — useful source exists, but one or more non-blocking discrepancies remain.
- `blocked` — identity, semantics or provenance cannot safely be resolved.
- `unknown` — evidence has not yet been obtained.
- `not-applicable` — the check does not apply to this record, with reason.

Do not collapse these outcomes into a single maturity score.

## 6. Reconciliation workflow

1. Extract declared entities, catalog repository references and pins from the root architecture model and current viewer graph.
2. Resolve every referenced repository against GitHub, including canonical/legacy names and redirects.
3. Inspect catalog-owned metadata and pointer files; preserve distinct catalog and allocation version fields.
4. Validate each allocation against the exact root-model and metamodel refs actually used by the consumer.
5. Compare current source refs with generated/published viewer artefacts and record publication lag.
6. Resolve or classify each discrepancy; link upstream CRs/ADRs and record owner/action where known.
7. Generate a deterministic inventory artefact and machine-readable validation report.
8. Review the inventory with maintainers before enabling public portfolio status claims.

No upstream catalog pointer or root-model allocation is to be rewritten by this CR. Remediation must be separately scoped to the owning repository and follow that repository's governance process.

## 7. Proposed deliverables

- A generated inventory manifest, provisionally `data/repository-inventory.json`.
- A human-readable reconciliation report, provisionally `docs/repository-reconciliation.md`.
- A deterministic audit script or workflow that can regenerate the manifest.
- A validation report covering all 48 graph-declared catalog repository references.
- A discrepancy register with evidence, severity, owning repository and remediation path.
- A data contract for the portal's future repository and catalog pages.

Exact file names and implementation location may be adjusted during technical design, but the deliverables and evidence requirements must remain.

## 8. Scope boundaries

### In scope

- Inventory of all catalog repositories declared in the current root model/viewer graph.
- Reconciliation of canonical and legacy repository identity.
- Validation of allocation pins, metamodel versions, catalog lifecycle and publication provenance.
- A machine-readable manifest and reproducible audit process.
- Classification and traceability of unresolved discrepancies.

### Out of scope

- Automatically changing root-model or catalog pointers.
- Performing repository transfers or renames.
- Rewriting catalog metadata or release tags.
- Redefining metamodel semantics or root-model allocations.
- Implementing the final OpenDEA portal pages or redesigning the viewer.
- Declaring every catalog complete or production-ready.

## 9. Acceptance criteria

- [ ] All 48 distinct catalog repository references in the current graph are represented in the inventory, including unresolved names.
- [ ] The inventory differentiates a missing repository, an inaccessible/unreadable file, a pending rename and a confirmed legacy alias.
- [ ] Root-model, metamodel and catalog versions are represented as separate fields.
- [ ] Each allocation pin is validated against its actual referenced source ref; no assumption is made that the viewer's latest root pin is automatically the consumer's validated pin.
- [ ] Catalog lifecycle and conformance are sourced from their respective owning evidence.
- [ ] Every material field is traceable to a repository, path, ref and commit SHA.
- [ ] Publication freshness and the difference between source and generated artefact are visible.
- [ ] The report records the discrepancy between the current viewer graph (118 relationships) and the site README (135 relationships), with the source of each count.
- [ ] The report does not claim portfolio-wide conformance or alignment until all relevant checks pass.
- [ ] No upstream repository content is modified by the reconciliation implementation.
- [ ] The manifest can be regenerated deterministically and validated in CI.
- [ ] The resulting data contract is suitable for the portal's repository and catalog experiences.

## 10. Decisions required

1. Approve the inventory as the source for portal repository/catalog status, while retaining upstream repositories as the authorities for their own fields.
2. Approve the proposed status vocabulary and the separation of identity, semantic alignment, lifecycle and publication state.
3. Confirm that unresolved repositories remain visible as unresolved records rather than being silently omitted.
4. Confirm that remediation of upstream discrepancies will proceed through separate CRs/PRs in their owning repositories.

## 11. Change control

CR-OP-002 governs the OpenDEA portal's portfolio reconciliation and generated inventory. It does not grant authority to mutate upstream model or catalog sources.

Any correction to an upstream allocation, entity identity, catalog status or release must be made in the owning repository under its established governance. The portal inventory is a checked projection of those authorities, not a replacement for them.

## 12. Initial evidence

- [Current viewer graph](https://github.com/technehub-labs/dea-web-viewer/blob/main/public/data/entity-graph.json)
- [Viewer data synchronization workflow](https://github.com/technehub-labs/dea-web-viewer/blob/main/.github/workflows/sync-from-dea-metamodel.yml)
- [Root architecture model](https://github.com/technehub-labs/dea-architecture-framework/blob/main/model/opendeam-model.yaml)
- [Root architecture VERSION](https://github.com/technehub-labs/dea-architecture-framework/blob/main/VERSION)
- [OpenDEA site README](https://github.com/OpenDEA/opendea.github.io/blob/main/README.md)
- [Business capabilities pointer](https://github.com/technehub-labs/dea-catalog-business-capabilities/blob/main/metamodel-pointer.yaml)
- [Patterns pointer](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/metamodel-pointer.yaml)
- [Actors pointer](https://github.com/technehub-labs/dea-catalog-actors/blob/main/metamodel-pointer.yaml)
- [Information system components legacy pointer](https://github.com/technehub-labs/dea-catalog-application-components/blob/main/metamodel-pointer.yaml)
- [Information system services pointer](https://github.com/technehub-labs/dea-catalog-information-system-services/blob/main/metamodel-pointer.yaml)

This evidence is deliberately identified as an initial sample. Full portfolio coverage is an acceptance requirement of the reconciliation work, not a claim already satisfied by this CR.
