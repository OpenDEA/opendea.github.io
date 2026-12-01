import json
import io
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from unittest.mock import patch

from tools.reconcile_repositories import (
    GitHubClient, allocation_entities, build_inventory, classify_record, full_repo_name,
    main, markdown_report, parse_pointer, pointer_identity,
)


POINTER = """id: dea:catalog-sample
name: Sample Catalog
version: 2.1.0
metamodel_version: 1.0.0
metamodel:
  entity_id: dea:entity-sample
  class_alias: Sample
  version: v0.9.1
catalog:
  repo: technehub-labs/dea-catalog-sample
  status: populated
"""


class FakeClient:
    def __init__(self, pointer=POINTER):
        graph = {
            "opendeam_model_pin": "v0.9.1",
            "opendeam_model_repo": "technehub-labs/dea-architecture-framework",
            "metamodel_version": "1.0.0",
            "entities": [{
                "catalog_repo": "dea-catalog-sample",
                "entity_id": "dea:entity-sample",
                "display_name": "Sample Entity",
                "layer": "L1",
                "status": "existing",
                "catalog_summary": {"catalog_name": "Sample Catalog"},
            }],
            "relationships": [],
        }
        self.files = {
            ("technehub-labs", "dea-web-viewer", "public/data/entity-graph.json"):
                {"content": json.dumps(graph), "sha": "a" * 40},
            ("technehub-labs", "dea-architecture-framework", "VERSION"):
                {"content": "0.9.1\n", "sha": "b" * 40},
            ("technehub-labs", "dea-architecture-framework", "model/opendeam-model.yaml"):
                {"content": "model:\n  version: 0.9.1\n", "sha": "c" * 40},
            ("OpenDEA", "opendea.github.io", "README.md"):
                {"content": "Sample source: 1 entities, 0 relationships\n", "sha": "d" * 40},
        }
        if pointer is not None:
            self.files[("technehub-labs", "dea-catalog-sample", "metamodel-pointer.yaml")] = {
                "content": pointer, "sha": "e" * 40,
                "html_url": "https://github.com/technehub-labs/dea-catalog-sample/blob/main/metamodel-pointer.yaml",
            }

    def get_file(self, owner, repo, path, ref="main"):
        return self.files.get((owner, repo, path))

    def list_org_repositories(self):
        return [{
            "name": "dea-catalog-sample", "default_branch": "main",
            "updated_at": "2026-12-01T00:00:00Z", "pushed_at": "2026-12-01T00:00:00Z",
            "archived": False, "html_url": "https://github.com/technehub-labs/dea-catalog-sample",
        }]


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

    def test_pin_mismatch_is_a_warning(self):
        state, issues = classify_record(True, [], True, True, "v0.8.0", "v0.9.1")
        self.assertEqual(state, "warning")
        self.assertIn("allocation_pin_differs_from_viewer_root_pin", issues)

    def test_inventory_schema_and_source_provenance(self):
        inventory = build_inventory(FakeClient())
        source = inventory["source"]
        record = inventory["catalogs"][0]

        self.assertEqual(
            set(inventory),
            {"schema_version", "generated_at", "source", "summary", "catalogs", "pointer_sources"},
        )
        self.assertEqual(inventory["schema_version"], "1.0.0")
        self.assertRegex(inventory["generated_at"], r"^\d{4}-\d{2}-\d{2}T.*Z$")
        self.assertEqual(source["viewer_graph"]["blob_sha"], "a" * 40)
        self.assertTrue(source["viewer_graph"]["url"].endswith("entity-graph.json"))
        self.assertEqual(source["root_model_version_file"]["blob_sha"], "b" * 40)
        self.assertEqual(source["root_model_version_file"]["repository"], "technehub-labs/dea-architecture-framework")
        self.assertTrue(source["root_model_version_file"]["url"].endswith("/VERSION"))
        self.assertEqual(source["root_model_definition"]["blob_sha"], "c" * 40)
        self.assertEqual(source["catalog_pointer_sources_scanned"], 1)
        self.assertEqual(source["catalog_pointer_files_found"], 1)
        self.assertEqual(source["catalog_pointer_files_parsed"], 1)
        self.assertEqual(source["catalog_pointer_files_missing"], 0)
        self.assertEqual(source["catalog_pointer_parse_failures"], 0)
        self.assertEqual(record["pointer_source"]["blob_sha"], "e" * 40)
        self.assertEqual(record["pointer_source"]["status"], "parsed")
        self.assertEqual(record["catalog_version"], "2.1.0")
        self.assertEqual(record["metamodel_version"], "1.0.0")
        self.assertEqual(record["allocation_root_model_version"], "v0.9.1")
        self.assertEqual(record["portal_state"], "unknown")
        self.assertEqual(record["semantic_conformance"], "not_run")

        summary = inventory["summary"]
        self.assertEqual(
            set(summary),
            {
                "catalog_references", "canonical_repositories_present",
                "canonical_repositories_missing", "legacy_candidates", "pointers_parsed",
                "allocation_pin_matches_viewer", "allocation_pin_differs_from_viewer",
                "allocation_pin_comparisons_unavailable", "portal_states",
            },
        )
        self.assertEqual(summary["allocation_pin_matches_viewer"], 1)
        self.assertEqual(summary["allocation_pin_differs_from_viewer"], 0)
        self.assertEqual(summary["allocation_pin_comparisons_unavailable"], 0)
        self.assertIn("Allocation pins differ from viewer root pin: **0**", markdown_report(inventory))

    def test_mismatched_pin_summary_contract_renders(self):
        inventory = build_inventory(FakeClient(POINTER.replace("v0.9.1", "v0.8.0")))
        self.assertEqual(inventory["summary"]["allocation_pin_differs_from_viewer"], 1)
        self.assertIn("Allocation pins differ from viewer root pin: **1**", markdown_report(inventory))

    def test_missing_pointer_is_recorded_and_blocked(self):
        inventory = build_inventory(FakeClient(pointer=None))
        record = inventory["catalogs"][0]
        source = inventory["pointer_sources"][0]

        self.assertEqual(source["status"], "missing")
        self.assertEqual(record["pointer_source"]["status"], "missing")
        self.assertFalse(record["pointer_found"])
        self.assertEqual(record["portal_state"], "blocked")
        self.assertIn("pointer_file_not_found", record["issues"])
        self.assertEqual(inventory["source"]["catalog_pointer_files_missing"], 1)

    def test_malformed_pointer_is_recorded_and_blocked(self):
        inventory = build_inventory(FakeClient(pointer="catalog: ["))
        record = inventory["catalogs"][0]

        self.assertEqual(inventory["pointer_sources"][0]["status"], "parse_error")
        self.assertTrue(inventory["pointer_sources"][0]["parse_error"])
        self.assertEqual(record["portal_state"], "blocked")
        self.assertIn("pointer_yaml_parse_error", record["issues"])

    def test_failed_report_render_does_not_write_partial_json(self):
        inventory = build_inventory(FakeClient())
        del inventory["summary"]["allocation_pin_differs_from_viewer"]
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch("tools.reconcile_repositories.build_inventory", return_value=inventory):
                with patch.object(sys, "argv", ["reconcile_repositories.py", "--output-dir", temp_dir]):
                    with self.assertRaises(KeyError):
                        main()
            self.assertFalse((Path(temp_dir) / "repository-inventory.json").exists())

    def test_invalid_graph_shapes_fail_closed(self):
        client = FakeClient()
        graph_key = ("technehub-labs", "dea-web-viewer", "public/data/entity-graph.json")
        client.files[graph_key]["content"] = json.dumps({"entities": [], "relationships": None})
        with self.assertRaisesRegex(RuntimeError, "no relationships array"):
            build_inventory(client)

    def test_missing_required_viewer_graph_fails_closed(self):
        client = FakeClient()
        client.files.pop(("technehub-labs", "dea-web-viewer", "public/data/entity-graph.json"))
        with self.assertRaisesRegex(RuntimeError, "Required viewer graph not found"):
            build_inventory(client)

    def test_missing_root_model_sources_fail_closed(self):
        client = FakeClient()
        client.files.pop(("technehub-labs", "dea-architecture-framework", "VERSION"))
        with self.assertRaisesRegex(RuntimeError, "Required root model VERSION file not found"):
            build_inventory(client)

        client = FakeClient()
        client.files.pop(("technehub-labs", "dea-architecture-framework", "model/opendeam-model.yaml"))
        with self.assertRaisesRegex(RuntimeError, "Required root model definition not found"):
            build_inventory(client)

    def test_github_not_found_is_missing_but_forbidden_fails(self):
        client = GitHubClient()
        not_found = HTTPError("https://api.github.com/file", 404, "Not Found", {}, io.BytesIO(b""))
        with patch("tools.reconcile_repositories.urlopen", side_effect=not_found):
            self.assertIsNone(client.get_json("https://api.github.com/file"))

        forbidden = HTTPError("https://api.github.com/file", 403, "Forbidden", {}, io.BytesIO(b"denied"))
        with patch("tools.reconcile_repositories.urlopen", side_effect=forbidden):
            with patch("tools.reconcile_repositories.time.sleep"):
                with self.assertRaisesRegex(RuntimeError, "GitHub API 403"):
                    client.get_json("https://api.github.com/file")


if __name__ == "__main__":
    unittest.main()
