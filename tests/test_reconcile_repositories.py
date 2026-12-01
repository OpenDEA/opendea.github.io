import unittest

from tools.reconcile_repositories import (
    allocation_entities, classify_record, full_repo_name,
    parse_pointer, pointer_identity,
)


class ReconciliationHelpersTest(unittest.TestCase):
    def test_full_repo_name(self):
        self.assertEqual(full_repo_name("https://github.com/technehub-labs/dea-catalog-patterns.git"),
                         "technehub-labs/dea-catalog-patterns")
        self.assertEqual(full_repo_name("technehub-labs/dea-catalog-patterns"),
                         "technehub-labs/dea-catalog-patterns")
        self.assertIsNone(full_repo_name(None))

    def test_distinct_version_fields_and_status(self):
        pointer = parse_pointer("""
id: dea:catalog-sample
name: Sample
version: 2.0.0
metamodel_version: 1.0.0
metamodel:
  version: v0.8.0
  entity_id: dea:entity-sample
catalog:
  repo: technehub-labs/dea-catalog-sample
  legacy_repo: technehub-labs/dea-catalog-old-sample
  status: scaffold
""")
        identity = pointer_identity(pointer, "technehub-labs/dea-catalog-old-sample")
        self.assertEqual(identity["catalog_version"], "2.0.0")
        self.assertEqual(identity["metamodel_version"], "1.0.0")
        self.assertEqual(identity["catalog_status"], "scaffold")

    def test_allocation_entities_include_children_and_legacy(self):
        pointer = {
            "metamodel": {"entity_id": "dea:entity-parent"},
            "entities": [{"entity_id": "dea:entity-child"}],
            "migration": {"legacy_records": [{"entity_id": "dea:entity-legacy"}]},
        }
        self.assertEqual({x["entity_id"] for x in allocation_entities(pointer)},
                         {"dea:entity-parent", "dea:entity-child", "dea:entity-legacy"})

    def test_legacy_ids_are_matched_as_allocation_aliases(self):
        pointer = {"metamodel": {"entity_id": "dea:PerformanceMetric", "version": "v0.2.1",
                                 "legacy_ids": ["dea:entity-metric", "Metric"]}}
        ids = {x["entity_id"] for x in allocation_entities(pointer)}
        self.assertIn("dea:entity-metric", ids)

    def test_missing_canonical_is_blocked(self):
        state, issues = classify_record(False, ["technehub-labs/dea-catalog-legacy"],
                                        True, True, "v0.7.0", "v0.9.1")
        self.assertEqual(state, "blocked")
        self.assertIn("legacy_repository_candidate_found", issues)
        self.assertIn("allocation_pin_differs_from_viewer_root_pin", issues)

    def test_clean_identity_is_unknown_until_conformance(self):
        state, issues = classify_record(True, [], True, True, "v0.9.1", "v0.9.1")
        self.assertEqual(state, "unknown")
        self.assertEqual(issues, ["semantic_conformance_not_run"])


if __name__ == "__main__":
    unittest.main()
