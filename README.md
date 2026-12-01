# OpenDEA Architecture Portal

The OpenDEA portal at <https://opendea.github.io/> connects the architecture model, its foundational sources, repository catalogues, and the interactive DEA Web Viewer. Source repositories own architecture definitions and catalog content; this site presents those sources and their generated provenance.

## Site routes

| URL | Purpose |
|---|---|
| <https://opendea.github.io/> | Architecture overview, foundations, repository tiers, generated inventory, relationships, and resources |
| <https://opendea.github.io/prototype.html> | Original DEA Web Viewer UX prototype, retained as a separate route |
| <https://technehub-labs.github.io/dea-web-viewer/> | Interactive visualization engine consuming published model artefacts |

The portal presents L1–L5 architecture layers separately from T0–T3 repository tiers. The 7×7 Enterprise Concept Framework is an orthogonal classification framework. The viewer visualizes model data but does not own its semantics.

## Run locally

This is a static site. Serve the repository root over HTTP so the inventory JSON and embedded viewer can load:

```sh
python3 -m http.server 8791 --bind 127.0.0.1
```

Then open <http://127.0.0.1:8791/>.

## Repository inventory

`data/reconciliation/repository-inventory.json` and `repository-reconciliation.md` are generated from the current viewer graph, the authoritative root-model repository, and public catalog pointer files. They preserve source refs and blob SHAs. The inventory reports observed identity and allocation discrepancies; it does not claim semantic conformance.

An earlier viewer UX plan README contained a relationship count that disagreed with the published graph. The dated [reconciliation baseline](docs/repository-reconciliation-baseline.md) preserves that discrepancy and its source evidence; use the generated inventory for the current graph count.

Regenerate with Python 3 and PyYAML installed. Set `GITHUB_TOKEN` to a token permitted to read the public source repositories to avoid unauthenticated API rate limits:

```sh
python3 -m pip install PyYAML==6.0.2
python3 tools/reconcile_repositories.py --output-dir data/reconciliation
```

The `OpenDEA portal validation` workflow runs reconciliation tests and generates a CI evidence artifact. The `Reconcile OpenDEA repository inventory` workflow refreshes the published files after generator changes and on its scheduled run. See [the inventory contract](docs/repository-inventory.md) and [CR-OP-002](change-requests/CR-OP-002.md).

## Main source authorities

- Root architecture: [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework)
- Canonical semantics and schemas: [dea-metamodel](https://github.com/technehub-labs/dea-metamodel)
- Governed concepts: [dea-concepts-model](https://github.com/technehub-labs/dea-concepts-model)
- Enterprise Concept Framework: [dea-metaframework](https://github.com/technehub-labs/dea-metaframework)
- Visualization engine: [dea-web-viewer](https://github.com/technehub-labs/dea-web-viewer)
