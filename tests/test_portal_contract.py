import json
import re
import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class PortalMarkup(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.resources = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.resources.append(attrs.get("href", ""))
        if tag in {"script", "iframe"} and "src" in attrs:
            self.resources.append(attrs["src"])


class PortalContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.markup = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.parser = PortalMarkup()
        cls.parser.feed(cls.markup)
        cls.inventory = json.loads(
            (ROOT / "data/reconciliation/repository-inventory.json").read_text(encoding="utf-8")
        )

    def test_navigation_fragments_and_local_routes_resolve(self):
        duplicate_ids = [value for value, count in Counter(self.parser.ids).items() if count > 1]
        self.assertEqual(duplicate_ids, [])
        known_ids = set(self.parser.ids)
        required_routes = {
            "overview", "architecture", "foundations", "repositories", "catalogs",
            "relationships", "explorer", "resources",
        }
        self.assertTrue(required_routes.issubset(known_ids))

        for href in self.parser.links:
            parts = urlsplit(href)
            if parts.scheme or parts.netloc:
                continue
            if parts.fragment:
                self.assertIn(unquote(parts.fragment), known_ids, href)
            if parts.path:
                target = ROOT / unquote(parts.path.lstrip("/"))
                self.assertTrue(target.is_file(), href)

        for resource in self.parser.resources:
            parts = urlsplit(resource)
            if parts.scheme or parts.netloc:
                continue
            target = ROOT / unquote(parts.path.lstrip("/"))
            self.assertTrue(target.is_file(), resource)

    def test_portal_preserves_authority_boundaries(self):
        for section in ("Architecture", "Foundations", "Repositories", "Catalogs", "Relationships", "Resources"):
            self.assertIn(f'href="#{section.lower()}"', self.markup)
        for layer in ("L1", "L2", "L3", "L4", "L5"):
            self.assertRegex(self.markup, rf">{layer}<")
        self.assertNotRegex(self.markup, r"\bL6\b|\bLayer 6\b")
        self.assertIn("orthogonal", self.markup.lower())
        self.assertIn("T0–T3", self.markup)
        self.assertIn("source repositories define the content", self.markup.lower())
        self.assertIn("viewer is the interactive visualization engine", self.markup)
        self.assertIn("does not claim semantic conformance", self.markup)
        self.assertIn("https://technehub-labs.github.io/dea-web-viewer/", self.markup)
        self.assertIn(
            "https://github.com/OpenDEA/opendea.github.io/blob/main/data/reconciliation/repository-reconciliation.md",
            self.markup,
        )

    def test_inventory_snapshot_has_consistent_schema_and_provenance(self):
        inventory = self.inventory
        self.assertEqual(inventory["schema_version"], "1.0.0")
        self.assertIn("T", inventory["generated_at"])
        self.assertIsInstance(inventory["catalogs"], list)
        summary = inventory["summary"]
        self.assertEqual(summary["catalog_references"], len(inventory["catalogs"]))
        self.assertEqual(
            sum(summary["portal_states"].values()),
            summary["catalog_references"],
        )
        for key in (
            "allocation_pin_matches_viewer",
            "allocation_pin_differs_from_viewer",
            "allocation_pin_comparisons_unavailable",
        ):
            self.assertIn(key, summary)

        source = inventory["source"]
        graph = source["viewer_graph"]
        self.assertTrue(graph["url"].startswith("https://github.com/"))
        self.assertRegex(graph["blob_sha"], r"^[0-9a-f]{40}$")
        for source_key in ("root_model_version_file", "root_model_definition", "portal_readme_claim"):
            evidence = source[source_key]
            self.assertTrue(evidence["repository"])
            self.assertTrue(evidence["path"])
            self.assertTrue(evidence["ref"])
            self.assertRegex(evidence["blob_sha"], r"^[0-9a-f]{40}$")

        for record in inventory["catalogs"]:
            self.assertIn(record["portal_state"], summary["portal_states"])
            pointer = record["pointer_source"]
            if pointer is None:
                self.assertFalse(record["canonical_repository_present"])
                self.assertEqual(record["portal_state"], "blocked")
                continue
            self.assertIn(pointer["status"], {"parsed", "missing", "parse_error"})
            if pointer["status"] == "parsed":
                self.assertTrue(pointer["url"].startswith("https://github.com/"))
                self.assertRegex(pointer["blob_sha"], r"^[0-9a-f]{40}$")

        self.assertTrue((ROOT / "data/reconciliation/repository-reconciliation.md").is_file())


if __name__ == "__main__":
    unittest.main()
