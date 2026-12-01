# CR-OP-001 — Establish the OpenDEA Architecture Portal

- **Status:** Proposed for review
- **Type:** Website architecture, information architecture and experience blueprint
- **Target repository:** `OpenDEA/opendea.github.io`
- **Change class:** Foundational / structural
- **First deliverable:** This blueprint
- **Implementation authority:** Separate follow-on pull requests after approval of this CR and its blueprint
- **Date:** 2026-12-01

## 1. Purpose

Reposition `https://opendea.github.io/` as the public-facing architecture portal for OpenDEA.

The portal must expose the actual architecture and the repositories that define, formalize, populate and render it. It is not primarily a thematic introduction to enterprise architecture, a design-review document, or a second implementation of the DEA Web Viewer.

The portal is an architectural interface over a distributed, repository-governed body of work. It makes that body of work understandable and explorable while preserving the authority of the repositories that own its semantics and content.

## 2. Problem statement

The current site is explicitly a **DEA Web Viewer UX Plan & Design Prototype**. Its homepage title, navigation, content and calls to action are about the viewer redesign. The repository README describes the same purpose and states that the prototype is a reference for implementation in `technehub-labs/dea-web-viewer`.

This creates a product-identity mismatch: the root site of the OpenDEA organisation presents a design plan for one tool instead of the OpenDEA architecture and repository ecosystem.

The correction is not a copy rewrite. It requires a new information architecture, repository-backed content model, viewer integration and publication contract.

## 3. Intended outcome

A visitor should be able to:

1. Understand what OpenDEA is by seeing its actual architecture and foundational artefacts.
2. Explore the architecture from layers and building blocks down to entities and typed relationships.
3. Move from an architectural entity to its normative metamodel definition and, where applicable, its owning catalog.
4. Understand how the catalogs, concepts, frameworks and architecture relate to one another.
5. Distinguish normative sources, derived artefacts, populated catalogs, scaffolds, proposals and experimental tooling.
6. Inspect the versions and provenance behind the content being displayed.
7. Reach the relevant source repository, specification, change request or contribution path without ambiguity.

## 4. Normative authority and repository boundaries

The portal MUST reflect the following authority boundaries. It MUST NOT become a competing semantic source of truth.

| Concern | Authority / owner | Portal responsibility |
|---|---|---|
| Root architecture | [`dea-architecture-framework`](https://github.com/technehub-labs/dea-architecture-framework) | Present layers, building blocks, entity allocation, relationships and root-model provenance |
| Enterprise Concept Framework | [`dea-metaframework`](https://github.com/technehub-labs/dea-metaframework) | Explain and expose the 7×7 ECF coordinate system and its use as orthogonal classification context |
| Canonical semantic model | [`dea-metamodel`](https://github.com/technehub-labs/dea-metamodel) | Link canonical entity/relationship definitions, schemas, specifications and conformance material |
| Concepts model | [`dea-concepts-model`](https://github.com/technehub-labs/dea-concepts-model) | Expose governed concept definitions and their relationship to ECF, metamodel and catalogs when verified |
| Reference catalogs | `dea-catalog-*` repositories | Present catalog identity, governed content, lifecycle/status, owning repository and model allocation |
| Interactive architecture viewer | [`dea-web-viewer`](https://github.com/technehub-labs/dea-web-viewer) | Supply interactive graph exploration; never define architecture semantics |
| Published viewer artefacts | [`technehub-labs.github.io/metamodel`](https://github.com/technehub-labs/technehub-labs.github.io/tree/main/metamodel) | Treat as the currently documented publication point consumed by the viewer; expose provenance explicitly |
| OpenDEA portal | [`OpenDEA/opendea.github.io`](https://github.com/OpenDEA/opendea.github.io) | Provide discovery, navigation, contextual explanation and integrated access to the authoritative sources |

### 4.1 Architecture layers versus repository tiers

The portal MUST preserve the terminology distinction:

- **Architecture layers:** L1–L5, defined by the root architecture model.
- **Repository tiers:** T0–T3, describing the position of repositories in the model/tooling ecosystem.
- **ECF:** an orthogonal 7×7 organizing and classification framework, not an architecture layer and not a repository tier.

The five architecture layers are:

- L1 — Ecosystem & Value Network
- L2 — Strategic & Governance
- L3 — Business Operating Model
- L4 — Digital & Intelligence
- L5 — Technology & Execution

The repository-stack view should be represented separately:

- T0 — Root architecture model
- T1 — Foundational models and metamodel
- T2 — Reference catalogs
- T3 — Tooling, viewers and applications

ECF is shown as an orthogonal framework that contextualizes concepts; it must not be drawn as T1 or L6.

### 4.2 Semantic boundary

The portal must preserve these distinctions:

- OpenDEA architecture defines enterprise architecture semantics.
- ECF contextualizes concepts through Domain × Stage coordinates.
- The metamodel formally represents entities, relationships and constraints.
- Catalogs instantiate and govern content under those constructs.
- Viewers and other tools consume published representations.

No portal-authored label, navigation grouping or visualization may silently redefine these constructs.

## 5. Target information architecture

The proposed primary navigation is:

1. **Overview** — concise orientation to OpenDEA, its architecture, foundations and repository ecosystem.
2. **Architecture** — architecture layers, building blocks, entities, relationships and architecture-level views.
3. **Explorer** — the interactive DEA Web Viewer, embedded or integrated with a clear full-screen/open-in-viewer fallback.
4. **Foundations** — root architecture framework, ECF, concepts model, metamodel, semantic architecture and specifications.
5. **Catalogs** — discoverable catalog index grouped by architectural entity, layer/building block and catalog family.
6. **Relationships** — cross-catalog and cross-concept navigation, dependencies, mappings and traceability.
7. **Resources** — specifications, schemas, governance, change requests, release artefacts and contribution guidance.
8. **Repositories** — repository ecosystem map with each repository's role, authority, current version and status.

Navigation labels may be refined during design, but the information responsibilities above must remain covered.

## 6. Core experiences

### 6.1 Overview

The homepage is an architecture entry point, not a marketing landing page. It should establish:

- What OpenDEA is and what it contains.
- The architecture at a glance, with direct entry into L1–L5.
- The relationship between foundations, metamodel, catalogs and tools.
- A visible route to the Architecture Explorer.
- A concise repository/portfolio status summary with links to evidence.

The opening viewport should show the architecture and its means of exploration, not a generic thematic illustration or an abstract AI/enterprise graphic.

### 6.2 Architecture Explorer

Reuse `technehub-labs/dea-web-viewer` as the interactive exploration engine. Do not fork its graph semantics, duplicate its rendering implementation or recreate its views in the portal.

The portal should provide an Explorer entry page or route that:

- Loads the viewer in an integrated, responsive frame if browser and deployment testing confirms this is reliable.
- Preserves entity and view deep links where possible.
- Provides a clear action to open the viewer directly in a full browser tab.
- Explains the provenance and version of the model being explored.
- Provides contextual links from selected entities to their metamodel and owning catalog sources.

If embedding proves unreliable, the fallback is a first-class portal page with a clearly contextualized launch into the viewer, not a duplicated viewer implementation.

Viewer capabilities to expose as available include canonical SVG, interactive canvas, relationship matrix, traceability, catalog browser, coverage and viewpoints. Maturity radar is experimental and disabled by default; it must remain visibly experimental unless its status changes upstream.

### 6.3 Foundations

Each foundational asset receives a concise, source-linked profile that states:

- Purpose and responsibility.
- What it owns normatively.
- What it consumes and what consumes it.
- Current version and lifecycle state, sourced from the repository.
- Key specifications, schemas, decisions and change requests.
- Link to the canonical GitHub repository.

Do not describe proposed or incomplete foundations as fully established.

### 6.4 Catalogs

Catalog discovery must be driven by the root model's catalog allocations and verified catalog metadata, rather than a manually curated list that will drift.

Each catalog entry should expose, where available:

- Catalog name, identifier and owning repository.
- Governing metamodel entity and class alias.
- Architecture layer and building block, or orthogonal dimension.
- Catalog lifecycle state (for example proposed, scaffold, populated, deprecated).
- Content counts and last-modified information, only where supplied by a trusted generated source.
- Catalog version and metamodel/root-model pins.
- Links to the catalog, its methodology, evidence, governance and release artefacts.

A catalog's existence in the root model does not mean it is populated. A repository marked scaffold or planned must not be presented as a mature catalog.

### 6.5 Relationships and traceability

The portal should make relationships explorable across the following boundaries:

- Architecture layer ↔ building block ↔ entity.
- Entity ↔ typed relationship ↔ related entity.
- Entity ↔ canonical metamodel definition.
- Entity ↔ owning catalog and its records.
- Catalog ↔ ECF coordinate(s), where declared.
- Foundation ↔ specification, schema, governance record and change request.

Relationship semantics must come from the metamodel or root model. The portal may add navigation and explanatory context, but may not infer or invent normative relationships.

## 7. Repository-backed data and publication contract

The site should be statically publishable, with repository data assembled at build time or through committed generated data. Browser-time dependence on the GitHub API should not be required for core navigation.

A generated site-data contract should carry, at minimum:

- Source repository and path.
- Source branch/tag/ref and commit SHA.
- Declared version from the authoritative version file or manifest.
- Artefact generation timestamp.
- Consumed dependency versions and refs.
- Data status and validation result.
- Source URL and last successful synchronization time.

The architecture graph should be sourced from the viewer's canonical published graph artefact, with explicit traceability to the root model and metamodel. The portal must not silently treat the viewer's vendored copy as normative.

The viewer repository currently documents this pipeline:

`dea-metamodel` / root-model-derived artefacts → published `technehub-labs.github.io/metamodel` artefacts → `dea-web-viewer/public/data` via scheduled/manual CI sync → interactive viewer.

The portal may consume the same published graph and related public metadata, but must retain the upstream provenance and identify any intermediate publication layer.

### 7.1 Version and drift integrity

Initial reconnaissance identified version signals that must be reconciled before the portal reports portfolio-wide alignment:

- `dea-architecture-framework/VERSION` reports **0.9.1** and the root model YAML declares **0.9.1**.
- The root framework README badge still advertises **v0.8.0-alpha**.
- The current viewer graph declares metamodel **1.0.0** and root-model pin **v0.9.1**.
- The business-capabilities catalog pointer still declares root-model version **v0.2.1**.
- The patterns catalog pointer declares root-model version **v0.8.0**.
- The root framework README acknowledges known downstream pin drift.

These are not to be normalized by hard-coding a preferred version into the portal. A separate repository reconciliation step must establish the actual pins, sync state and conformance status. The portal must display discrepancies as discrepancies until resolved.

## 8. Visual and interaction direction

The visual direction is a professional architecture workbench and reference portal:

- White or near-white canvas, restrained neutral surfaces and a disciplined typographic hierarchy.
- Architecture-layer colors may be consumed from the canonical model palette; they must not be redefined independently.
- Strong information hierarchy, readable diagrams, clear provenance and stable navigation.
- Use real architecture diagrams and model-derived views wherever possible.
- Avoid decorative, generic AI imagery and schematic graphics that do not represent actual repository content.
- Responsive behaviour is a baseline requirement for all primary journeys.
- Support keyboard navigation, semantic structure, sufficient contrast, reduced motion and accessible diagram alternatives.
- Use progressive disclosure for detailed entity metadata, source lineage and governance information.

## 9. Scope

### In scope for this CR

- Establishing the portal's product identity and responsibilities.
- Defining the repository authority model and terminology boundaries.
- Defining target information architecture and principal user journeys.
- Defining the viewer integration boundary.
- Defining repository-backed content and provenance requirements.
- Defining the visual/interaction direction and acceptance criteria.
- Identifying dependencies, risks and unresolved decisions.

### Out of scope for this CR

- Rewriting the OpenDEA metamodel, root model, ECF or catalog content.
- Changing the implementation or semantics of `dea-web-viewer`.
- Repairing upstream repository version pins or catalog drift.
- Declaring incomplete catalogs or proposed foundations complete.
- Implementing the final homepage, catalog pages or viewer integration.
- Replacing GitHub as the governance and source-control system.

These may be addressed by separately scoped follow-on CRs or implementation PRs.

## 10. Delivery sequence

1. **CR-OP-001 blueprint review** — approve the portal's responsibilities, architecture boundaries, IA, viewer strategy and data/provenance contract.
2. **Repository and publication reconciliation** — validate root-model, metamodel, catalog and viewer artefact refs; record unresolved drift and establish a trustworthy portfolio manifest.
3. **Portal foundation** — implement site shell, navigation, design tokens, responsive layout and build-time data pipeline.
4. **Architecture and Explorer experiences** — publish model-derived architecture views and integrate the existing viewer.
5. **Foundations and catalog experiences** — add repository-backed profiles, catalog index and cross-links.
6. **Relationships and resources** — expose traceability, specifications, governance, CRs and contribution paths.
7. **CI, validation and release** — enforce source freshness, schema validation, link integrity, accessibility and deployment checks.

No homepage implementation should begin before the blueprint and source-data contract are reviewed.

## 11. Acceptance criteria

The blueprint is acceptable when reviewers can confirm that:

- [ ] The site is explicitly positioned as the OpenDEA architecture portal, not the DEA Web Viewer UX plan.
- [ ] Normative authority is assigned to the correct repositories.
- [ ] L1–L5 architecture layers are clearly distinguished from T0–T3 repository tiers.
- [ ] ECF is represented as orthogonal classification context, not as a layer or tier.
- [ ] The existing DEA Web Viewer is reused as a consumer application rather than reimplemented.
- [ ] The proposed navigation covers architecture, foundations, catalogs, relationships, resources and repositories.
- [ ] Catalog discovery and status are grounded in repository data.
- [ ] The data contract carries source refs, versions, timestamps and validation/provenance state.
- [ ] Known version discrepancies are explicitly recorded and not presented as aligned.
- [ ] Proposed, scaffold, populated, experimental and normative assets are visibly distinguished.
- [ ] The design direction is responsive, accessible, restrained and based on actual model artefacts.
- [ ] Follow-on implementation work can be divided into reviewable, independently testable PRs.

## 12. Risks and dependencies

| Risk / dependency | Required treatment |
|---|---|
| Root README, VERSION and consumer pins disagree | Reconcile source refs and expose observed drift; do not infer alignment |
| Viewer graph is an intermediate published artefact | Preserve provenance back to root model and metamodel |
| Catalog metadata is incomplete or stale | Show unknown/incomplete state rather than fabricate counts or maturity |
| Viewer embedding is constrained by browser or deployment behaviour | Test early; retain direct-viewer fallback |
| Source repositories evolve independently | Use build-time generated manifests and freshness validation |
| Proposed foundations appear beside normative assets | Display lifecycle and authority labels consistently |

## 13. Decisions required at blueprint review

1. Confirm the primary navigation and the distinction between Architecture and Explorer.
2. Confirm an embedded viewer with a direct-viewer fallback as the preferred integration strategy, subject to a technical proof.
3. Confirm that repository-backed content and version/provenance status are first-class portal features.
4. Confirm that repository reconciliation precedes any portfolio status dashboard or catalog completeness claim.

## 14. Change control

This CR establishes the target experience and its architectural boundaries. Approval authorizes preparation of scoped implementation PRs against this blueprint; it does not authorize semantic changes to upstream model or catalog repositories.

Any change to repository authority, architecture-layer semantics, ECF's orthogonal position, or the viewer's consumer-only role requires explicit review and a revised decision record.

---

## Reconnaissance evidence

The initial review used the current default-branch content of:

- [OpenDEA portal README](https://github.com/OpenDEA/opendea.github.io/blob/main/README.md)
- [OpenDEA portal homepage](https://github.com/OpenDEA/opendea.github.io/blob/main/index.html)
- [OpenDEAM root framework README](https://github.com/technehub-labs/dea-architecture-framework/blob/main/README.md)
- [OpenDEAM root model](https://github.com/technehub-labs/dea-architecture-framework/blob/main/model/opendeam-model.yaml)
- [OpenDEAM VERSION](https://github.com/technehub-labs/dea-architecture-framework/blob/main/VERSION)
- [DEA metamodel README](https://github.com/technehub-labs/dea-metamodel/blob/main/README.md)
- [ECF README](https://github.com/technehub-labs/dea-metaframework/blob/main/README.md)
- [DEA Web Viewer README](https://github.com/technehub-labs/dea-web-viewer/blob/main/README.md)
- [Viewer entity graph](https://github.com/technehub-labs/dea-web-viewer/blob/main/public/data/entity-graph.json)
- [Viewer sync workflow](https://github.com/technehub-labs/dea-web-viewer/blob/main/.github/workflows/sync-from-dea-metamodel.yml)
- [Business capabilities catalog pointer](https://github.com/technehub-labs/dea-catalog-business-capabilities/blob/main/metamodel-pointer.yaml)
- [Architecture patterns catalog pointer](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/metamodel-pointer.yaml)

This reconnaissance is a baseline, not a claim that all upstream repositories have been exhaustively audited. The repository reconciliation phase must validate all in-scope consumers and the current published artefacts.
