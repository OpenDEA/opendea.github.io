# OpenDEA Repository Reconciliation Baseline

- **Date:** 2026-12-01
- **Related change:** [CR-OP-001 — Establish the OpenDEA Architecture Portal](../change-requests/CR-OP-001.md)
- **Status:** Initial evidence baseline; remediation decisions remain open
- **Scope:** Root architecture, canonical metamodel, published graph artefacts, viewer synchronization and sampled catalog pointers

## 1. Executive finding

The current OpenDEA architecture data is sufficiently structured to support a repository-backed portal, but it is not yet safe to publish a single portfolio-wide "aligned" or "current" status without improving provenance.

The main issue is not simply that some README badges and catalog pointers are old. The current graph's `opendeam_model_pin` field is a semantic-version fallback, not necessarily an immutable Git ref. The root-model synchronization workflow sends a commit SHA to the metamodel consumer, while the graph generator writes `v{model.version}` when it was given a checked-out file rather than a tag. The graph therefore reports `v0.9.1` even though the root repository's published tags currently stop at `v0.9.0`.

The portal must not interpret that field as proof that tag `v0.9.1` exists or that a downstream consumer is pinned to an immutable commit.

## 2. Verified source and artefact state

### 2.1 Root architecture repository

Repository: [technehub-labs/dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework)

- `VERSION` contains `0.9.1`.
- `model/opendeam-model.yaml` declares model version `0.9.1`.
- The current `main` ref resolved during reconnaissance to commit `11594dfad2e32689d6e5a9eef085d81edd1fceeb`.
- The published tag list includes `v0.9.0` but does not include `v0.9.1`.
- The README badge was observed advertising `v0.8.0-alpha`.

**Interpretation:** model working version, README badge and tag inventory do not currently provide one consistent release signal. The portal should display declared model version and immutable source commit separately. Do not create or assume a tag as part of portal implementation.

### 2.2 Canonical metamodel

Repository: [technehub-labs/dea-metamodel](https://github.com/technehub-labs/dea-metamodel)

- The published tag list includes `v1.0.0`.
- The graph declares `metamodel_version: 1.0.0`.
- The graph schema and generated viewer artefacts are published through [technehub-labs.github.io/metamodel](https://github.com/technehub-labs/technehub-labs.github.io/tree/main/metamodel).

**Interpretation:** the metamodel version has a corresponding published tag. The portal still needs the source commit SHA and publication timestamp to prove which exact metamodel artefact was consumed.

### 2.3 Graph publication and viewer copy

Repositories and artefacts:

- [Canonical metamodel graph in dea-metamodel](https://github.com/technehub-labs/dea-metamodel/blob/main/viewer/entity-graph.json)
- [Published graph](https://github.com/technehub-labs/technehub-labs.github.io/blob/main/metamodel/entity-graph.json)
- [Viewer's vendored graph](https://github.com/technehub-labs/dea-web-viewer/blob/main/public/data/entity-graph.json)

Observed data in the graph:

| Field | Observed value |
|---|---:|
| Root model semantic version label | `v0.9.1` |
| Metamodel version | `1.0.0` |
| Architecture entities | 81 |
| Relationships | 118 |
| Entities with catalog repository allocation | 53 |
| Entities carrying catalog summary | 26 |
| Existing entity status | 5 |
| Scaffold entity status | 3 |
| Proposed entity status | 7 |
| Planned entity status | 66 |

The published graph and viewer's vendored graph were byte-identical at the time of inspection. The viewer's README and `sync-from-dea-metamodel.yml` describe the viewer as a consumer and schedule synchronization every six hours.

The catalog summary snapshots in the graph carry generation timestamps between **2026-11-08 12:48:50Z and 12:48:55Z**. These are approximately three weeks old at the time of this baseline. The viewer's six-hour sync schedule only copies changed published artefacts; it cannot refresh stale upstream catalog summaries by itself.

**Interpretation:** graph publication and viewer copy are currently consistent with each other, but the graph's catalog-summary data is not fresh enough to support a current portfolio dashboard. The portal should show the data timestamp and freshness state and should not silently present these summary counts as live.

### 2.4 Root model → metamodel generation contract

The current root repository workflow `.github/workflows/fan-out.yml` sends the triggering `github.sha` in the `model_version` field to `dea-metamodel`.

The metamodel receiver `.github/workflows/opendeam-sync.yml` checks out the root model using that supplied value and regenerates the graph from the checked-out model file.

The graph generator `.github/scripts/generate_entity_graph.py` sets:

- `opendeam_model_pin = args.model_tag` when invoked with `--model-tag`;
- otherwise, `opendeam_model_pin = v{model.version}` when invoked with a checked-out file.

The receiver invokes the generator with `--model`, not `--model-tag`.

**Interpretation:** the current `opendeam_model_pin` value is a model-version label in this pipeline, not an immutable tag or commit reference. The fan-out event does carry a commit SHA, but that provenance is not retained in the graph's pin field. This is the most important data-contract gap for the portal.

The Pages publisher then copies the metamodel repository's `viewer/entity-graph.json` into its public `metamodel/` directory on an hourly safety-net schedule or a repository-dispatch event. The viewer consumes that published copy. The portal should retain this complete chain rather than flattening it to a single "version" label.

### 2.5 Sample catalog pointer state

The two sampled catalog pointers confirm that downstream allocations are not uniformly aligned to the current root model version:

| Catalog | Pointer's root-model version | Current declared root model |
|---|---:|---:|
| [Business Capabilities](https://github.com/technehub-labs/dea-catalog-business-capabilities/blob/main/metamodel-pointer.yaml) | `v0.2.1` | `0.9.1` |
| [Architecture Patterns](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/metamodel-pointer.yaml) | `v0.8.0` | `0.9.1` |

Both pointer files describe their allocation blocks as generated/validated against root-model refs. They must not be manually rewritten by the portal. The owning catalog and root-model governance processes must determine whether these are legitimate historical pins, stale consumer pins, or consumers awaiting a governed regeneration.

This is a sample, not an exhaustive audit of every catalog repository.

## 3. What the portal can safely publish now

The following are suitable for an initial portal data view, provided source refs and freshness metadata are shown:

- Root model declared version and current source commit.
- Architecture layers L1–L5 and the root model's entity/relationship graph.
- ECF and other declared orthogonal dimensions.
- Canonical metamodel version and its published schema links.
- Catalog allocations and lifecycle status declared in the root graph.
- The existence of published viewer artefacts and the viewer application.
- Direct links to each authoritative repository.

The portal should not yet publish these as authoritative portfolio claims:

- "All repositories are aligned to the current root model."
- "All catalog summaries are current."
- "All allocated catalogs are populated."
- "The graph's `v0.9.1` value is an immutable Git tag."
- Portfolio-wide completeness, adoption or conformance percentages derived from the sampled graph alone.

## 4. Required reconciliation actions

These actions are recommendations for the relevant repository owners. This baseline does not modify upstream repositories.

### R1 — Clarify root-model release identity

- Confirm whether `0.9.1` is intended to be a released, immutable root-model version.
- If it is, use the root repository's release governance to publish the corresponding tag and align its README/version badge.
- If it is not, preserve the distinction between working model version and release tag.
- Do not create a tag or change the model version solely to satisfy the portal.

### R2 — Preserve immutable generation provenance

Extend the generated graph or an adjacent signed/generated provenance manifest to include:

- root repository;
- root model declared version;
- exact root commit SHA used for generation;
- tag/ref supplied by the source workflow, if any;
- metamodel repository and exact commit SHA;
- metamodel declared version and tag/ref, if any;
- graph generation timestamp;
- publication commit SHA and timestamp;
- downstream viewer synchronization commit SHA and timestamp.

The current `opendeam_model_pin` field should not be silently reinterpreted. A backward-compatible new field such as `opendeam_model_source_sha` and an explicit `opendeam_model_source_ref` would be safer.

### R3 — Reconcile catalog pointers through their owners

Audit all catalog repositories declared by the root model. For each, record:

- current pointer version and exact ref;
- root model allocation expected by current root model;
- pointer validation result;
- catalog lifecycle and population state;
- last successful conformance run;
- required governed update, if any.

Any pointer regeneration must follow the relevant root-model and catalog governance process.

### R4 — Refresh catalog summary data at source

Determine why graph summary timestamps remain at 2026-11-08 despite downstream scheduled syncs. Inspect the upstream summary builder and its input source; refresh at the source and republish the graph. Do not patch summary data in the portal or viewer.

### R5 — Establish a generated portal manifest

Build a site-consumable manifest from authoritative and published repository metadata. It should separate:

- source declarations;
- immutable refs;
- derived artefact refs;
- catalog lifecycle;
- validation state;
- freshness state.

The manifest should be generated at build time and validated by CI. Browser-time GitHub API calls should not be required for core navigation.

## 5. Recommended portal display model

Every repository or artefact profile should distinguish these fields:

| Display concept | Meaning |
|---|---|
| Declared version | Version stated by the source model or manifest |
| Published tag | Immutable Git tag, if one exists |
| Source commit | Exact commit from which the artefact was generated |
| Published commit | Commit that hosts the public generated artefact |
| Consumed commit | Exact commit or artifact revision copied by a downstream consumer |
| Validation | Result of the relevant source or consumer conformance check |
| Freshness | Age of the generated/published data, with threshold and last successful sync |

Do not collapse these into a single green "current" badge. A source may be current while a downstream consumer is stale; a tag may be absent while the main-branch source has a declared version; a viewer copy may be byte-identical to a published graph whose embedded catalog summaries are stale.

## 6. Decisions for the next implementation gate

1. Adopt a generated portal manifest as the primary source for repository and artefact status.
2. Require immutable source commit provenance, not just semantic-version strings.
3. Show catalog lifecycle and catalog-data freshness independently.
4. Treat root-model tag and catalog-pointer remediation as upstream governance work, not portal-side correction.
5. Keep the current viewer graph as the initial architecture visualization input, but label its source and freshness accurately until the provenance contract is improved.

## 7. Evidence and limits

This baseline was assembled from current public default-branch files and GitHub refs in the repositories linked above, including:

- `dea-architecture-framework/VERSION`, `model/opendeam-model.yaml`, `.github/workflows/fan-out.yml`;
- `dea-metamodel/.github/workflows/opendeam-sync.yml`, `.github/scripts/generate_entity_graph.py`, `viewer/entity-graph.json`, and published tag refs;
- `technehub-labs.github.io/.github/workflows/sync-metamodel.yml` and `metamodel/entity-graph.json`;
- `dea-web-viewer/README.md`, `.github/workflows/sync-from-dea-metamodel.yml`, and `public/data/entity-graph.json`;
- business-capabilities and patterns catalog `metamodel-pointer.yaml` files.

This is a targeted baseline, not a complete portfolio conformance audit. No upstream repository files were modified during this investigation.
