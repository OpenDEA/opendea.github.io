# OpenDEA Repository and Publication Reconciliation

> Generated: 2026-12-07T19:06:32Z

## Source baseline

- Viewer graph: technehub-labs/dea-web-viewer/public/data/entity-graph.json
- Viewer graph blob: 1a6f0509396c7612d099a1513a613ce1ff9a86d0
- Root-model pin declared by graph: v0.9.1
- Metamodel version declared by graph: 1.0.0
- Entities / relationships: **81 / 118**

- Root VERSION file: **0.9.1**
- Portal README claim: **81 entities / 135 relationships**
- README vs viewer graph relationship difference: **17**

## Summary

- Catalog references: **48**
- Canonical repositories present: **43**
- Canonical repositories not found in public inventory: **5**
- Legacy candidates: **4**
- Pointer files parsed: **47**
- Allocation pins equal viewer root pin: **0**
- Allocation pins differ from viewer root pin: **45**
- Allocation pin comparisons unavailable: **3**
- Semantic conformance checks run: **0** (not performed by this inventory pipeline)

## Inventory

| Catalog repository | Catalog | Entity | Catalog state | Root pin | Identity | Portal state |
|---|---|---|---|---|---|---|
| technehub-labs/dea-catalog-actors | Actor | dea:entity-actor | scaffold | v0.2.1 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-ai-ml-models | AI/ML Model | dea:entity-ai-ml-model | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-api-contracts | API | dea:entity-api | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-application-components | Information System Component | dea:entity-application-component, dea:entity-infrastructure-component, dea:entity-integration-component | planned | — | canonical_repository_present | blocked |
| technehub-labs/dea-catalog-blueprints | Blueprint | dea:entity-blueprint | planned | v0.4.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-business-capabilities | Business Capability | dea:entity-capability | populated | v0.2.1 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-business-objects | Business Object | dea:entity-business-object | scaffold | v0.2.1 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-change-initiatives | Change Initiative | dea:entity-change-initiative | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-concepts | Concept | dea:entity-concept | proposed | v0.4.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-controls | Control | dea:entity-control | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-data-entities | Data Entity | dea:entity-data-entity | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-data-products | Data Product | dea:entity-data-product | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-digital-business-service-factory | Business Service | dea:entity-business-service, dea:entity-solution-component | existing | v0.2.1 | legacy_repository_candidate | blocked |
| technehub-labs/dea-catalog-digital-identities | Digital Identity | dea:entity-digital-identity | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-ecosystem-platforms | Ecosystem Platform | dea:entity-ecosystem-platform | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-event-streams | Event | dea:entity-event | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-experiments | Experiment | dea:entity-experiment | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-financial-resources | Financial Resource | dea:entity-financial-resource | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-guardrails | Guardrail | dea:entity-guardrail | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-information-assets | Information Asset | dea:entity-information-asset | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-information-classes | Information Class | dea:entity-information-class | planned | v0.2.1 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-information-models | Information Model | dea:entity-information-model | active | v0.9.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-information-system-components | Information System Component | dea:entity-information-system-component | planned | v0.7.0 | legacy_repository_candidate | blocked |
| technehub-labs/dea-catalog-information-system-functions | Information System Function | dea:entity-information-system-function | planned | v0.7.0 | legacy_repository_candidate | blocked |
| technehub-labs/dea-catalog-information-system-integration-interfaces | — | dea:entity-integration-interface | unknown | — | canonical_repository_not_found | blocked |
| technehub-labs/dea-catalog-information-system-services | Information System Service | dea:entity-information-system-service | populated | v0.7.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-intangible-resources | Intangible Resource | dea:entity-intangible-resource | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-investment-initiatives | Investment Initiative | dea:entity-investment-initiative | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-journey-touchpoints | Journey Touchpoint | dea:entity-journey-touchpoint | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-knowledge-assets | Knowledge Asset | dea:entity-knowledge-asset | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-metrics | Performance Metric | dea:entity-metric | existing | v0.2.1 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-model-deployments | Model Deployment | dea:entity-model-deployment, dea:entity-model-feedback-signal | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-organizational-units | Organizational Unit | dea:entity-organizational-unit | scaffold | v0.2.1 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-patterns | Architecture Pattern | dea:entity-architecture-pattern, dea:entity-technology | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-physical-resources | Physical Resource | dea:entity-physical-resource | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-platform-services | Platform Service | dea:entity-platform-service | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-processes | Business Process | dea:entity-business-process | semantic-baseline (CR-BP-SPEC-BP-01) | v0.6.0 | legacy_repository_candidate | blocked |
| technehub-labs/dea-catalog-regulations | Regulation | dea:entity-regulation | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-risk-register | Risk | dea:entity-risk | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-roles | Role | dea:entity-role | proposed | v0.3.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-signals | Signal | dea:entity-signal | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-skills | Skill | dea:entity-skill | proposed | v0.3.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-stakeholders | Stakeholders | dea:entity-stakeholder | active | v0.9.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-strategic-objectives | Strategic Objective | dea:entity-strategic-objective | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-system-functions | Information System Function | dea:entity-system-function | planned | — | canonical_repository_present | blocked |
| technehub-labs/dea-catalog-technology-radar | Technology Radar Entry | dea:entity-technology-radar-entry | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-tenets | Tenet | dea:entity-tenet | active | v0.8.0 | canonical_repository_present | warning |
| technehub-labs/dea-catalog-value-streams | Value Stream | dea:entity-value-stream | planned | v0.2.1 | canonical_repository_present | warning |

## Discrepancies

### technehub-labs/dea-catalog-actors
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-actors/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-ai-ml-models
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-ai-ml-models/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-api-contracts
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-api-contracts/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-application-components
- Portal state: **blocked**
- Issues: graph_entity_not_found_in_pointer
- Pointer source: https://github.com/technehub-labs/dea-catalog-application-components/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-blueprints
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-blueprints/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-business-capabilities
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-business-capabilities/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-business-objects
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-business-objects/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-change-initiatives
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-change-initiatives/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-concepts
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-concepts/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-controls
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-controls/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-data-entities
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-data-entities/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-data-products
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-data-products/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-digital-business-service-factory
- Portal state: **blocked**
- Issues: canonical_repository_not_found_in_public_inventory, legacy_repository_candidate_found, allocation_pin_differs_from_viewer_root_pin, pointer_source_is_legacy_repository
- Legacy candidates: technehub-labs/dea-catalog-business-services
- Pointer source: https://github.com/technehub-labs/dea-catalog-business-services/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-digital-identities
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-digital-identities/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-ecosystem-platforms
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-ecosystem-platforms/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-event-streams
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-event-streams/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-experiments
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-experiments/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-financial-resources
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-financial-resources/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-guardrails
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-guardrails/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-information-assets
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-information-assets/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-information-classes
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-information-classes/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-information-models
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-information-models/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-information-system-components
- Portal state: **blocked**
- Issues: canonical_repository_not_found_in_public_inventory, legacy_repository_candidate_found, allocation_pin_differs_from_viewer_root_pin, pointer_source_is_legacy_repository
- Legacy candidates: technehub-labs/dea-catalog-application-components
- Pointer source: https://github.com/technehub-labs/dea-catalog-application-components/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-information-system-functions
- Portal state: **blocked**
- Issues: canonical_repository_not_found_in_public_inventory, legacy_repository_candidate_found, allocation_pin_differs_from_viewer_root_pin, pointer_source_is_legacy_repository
- Legacy candidates: technehub-labs/dea-catalog-system-functions
- Pointer source: https://github.com/technehub-labs/dea-catalog-system-functions/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-information-system-integration-interfaces
- Portal state: **blocked**
- Issues: canonical_repository_not_found_in_public_inventory, pointer_not_available

### technehub-labs/dea-catalog-information-system-services
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-information-system-services/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-intangible-resources
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-intangible-resources/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-investment-initiatives
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-investment-initiatives/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-journey-touchpoints
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-journey-touchpoints/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-knowledge-assets
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-knowledge-assets/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-metrics
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-metrics/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-model-deployments
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-model-deployments/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-organizational-units
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-organizational-units/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-patterns
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-patterns/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-physical-resources
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-physical-resources/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-platform-services
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-platform-services/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-processes
- Portal state: **blocked**
- Issues: canonical_repository_not_found_in_public_inventory, legacy_repository_candidate_found, allocation_pin_differs_from_viewer_root_pin, pointer_source_is_legacy_repository
- Legacy candidates: technehub-labs/dea-catalog-business-processes
- Pointer source: https://github.com/technehub-labs/dea-catalog-business-processes/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-regulations
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-regulations/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-risk-register
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-risk-register/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-roles
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-roles/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-signals
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-signals/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-skills
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-skills/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-stakeholders
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-stakeholders/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-strategic-objectives
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-strategic-objectives/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-system-functions
- Portal state: **blocked**
- Issues: graph_entity_not_found_in_pointer
- Pointer source: https://github.com/technehub-labs/dea-catalog-system-functions/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-technology-radar
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-technology-radar/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-tenets
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-tenets/blob/main/metamodel-pointer.yaml

### technehub-labs/dea-catalog-value-streams
- Portal state: **warning**
- Issues: allocation_pin_differs_from_viewer_root_pin
- Pointer source: https://github.com/technehub-labs/dea-catalog-value-streams/blob/main/metamodel-pointer.yaml

## Interpretation

unknown means identity and declaration checks found no discrepancy, but semantic conformance has not been run. warning indicates a known discrepancy. blocked means the canonical repository, pointer or entity allocation could not be established.

The viewer graph is a discovery projection, not the authority for catalog lifecycle or semantic conformance. Catalog lifecycle is read from the owning pointer. Existence does not imply population or conformance.

No upstream model or catalog files were modified.
