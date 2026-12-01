#!/usr/bin/env python3
"""Generate a provenance-aware inventory of OpenDEA catalog repositories."""
from __future__ import annotations
import argparse, base64, json, os, re, sys, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
import yaml

API = "https://api.github.com"
ORG = "technehub-labs"
VIEWER_REPO = "dea-web-viewer"
ROOT_MODEL_REPO = "dea-architecture-framework"
GRAPH_PATH = "public/data/entity-graph.json"
POINTER_PATH = "metamodel-pointer.yaml"
USER_AGENT = "opendea-repository-reconciliation/1.0"


class GitHubClient:
    def __init__(self):
        self.token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

    def get_json(self, url):
        headers = {"Accept": "application/vnd.github+json",
                   "X-GitHub-Api-Version": "2022-11-28",
                   "User-Agent": USER_AGENT}
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        for attempt in range(4):
            try:
                with urlopen(Request(url, headers=headers), timeout=30) as response:
                    return json.loads(response.read().decode("utf-8"))
            except HTTPError as exc:
                if exc.code == 404:
                    return None
                if exc.code in (403, 429) and attempt < 3:
                    time.sleep(max(int(exc.headers.get("Retry-After", "0") or "0"), 2 ** attempt))
                    continue
                raise RuntimeError(f"GitHub API {exc.code} for {url}: {exc.read().decode('utf-8', errors='replace')[:400]}") from exc
            except (URLError, TimeoutError) as exc:
                if attempt == 3:
                    raise RuntimeError(f"GitHub request failed: {exc}") from exc
                time.sleep(2 ** attempt)
        raise RuntimeError("GitHub request exhausted retries: " + url)

    def get_file(self, owner, repo, path, ref="main"):
        url = f"{API}/repos/{owner}/{repo}/contents/{quote(path)}?ref={quote(ref)}"
        item = self.get_json(url)
        if not item or item.get("type") != "file":
            return None
        content = base64.b64decode(item.get("content", "")).decode("utf-8")
        return {"content": content, "sha": item.get("sha"),
                "path": item.get("path", path), "html_url": item.get("html_url")}

    def list_org_repositories(self):
        repos, page = [], 1
        while True:
            batch = self.get_json(f"{API}/orgs/{ORG}/repos?type=public&per_page=100&page={page}")
            if not isinstance(batch, list):
                raise RuntimeError("Unexpected repository-list response for " + ORG)
            repos.extend(batch)
            if len(batch) < 100:
                return repos
            page += 1


def full_repo_name(value):
    if not isinstance(value, str) or not value.strip():
        return None
    value = value.strip()
    match = re.search(r"github\.com[:/]([^/\s]+)/([^/\s]+?)(?:\.git)?(?:[/\s?#]|$)", value)
    if match:
        return match.group(1) + "/" + match.group(2)
    return value if re.fullmatch(r"[^/\s]+/[^/\s]+", value) else None


def parse_pointer(content):
    value = yaml.safe_load(content)
    if not isinstance(value, dict):
        raise ValueError("Pointer YAML root must be a mapping")
    return value


def allocation_entities(pointer):
    result = []
    primary = pointer.get("metamodel")
    if isinstance(primary, dict):
        result.append(primary)
    # Some core entities have a canonical metamodel identifier plus explicit
    # legacy OpenDEAM allocation IDs. Preserve those as identity aliases.
    for allocation in list(result):
        legacy_ids = allocation.get("legacy_ids")
        if isinstance(legacy_ids, list):
            result.extend({"entity_id": value, "class_alias": allocation.get("class_alias"),
                           "version": allocation.get("version"), "legacy_identity": True}
                          for value in legacy_ids if isinstance(value, str))
    if isinstance(pointer.get("entities"), list):
        result.extend(x for x in pointer["entities"] if isinstance(x, dict))
    migration = pointer.get("migration")
    if isinstance(migration, dict) and isinstance(migration.get("legacy_records"), list):
        result.extend(x for x in migration["legacy_records"] if isinstance(x, dict))
    return result


def pointer_identity(pointer, source_repo):
    catalog = pointer.get("catalog") if isinstance(pointer.get("catalog"), dict) else {}
    links = pointer.get("links") if isinstance(pointer.get("links"), dict) else {}
    rename = catalog.get("rename") if isinstance(catalog.get("rename"), dict) else {}
    declarations = {
        "catalog_repo": full_repo_name(catalog.get("repo")),
        "legacy_repo": full_repo_name(catalog.get("legacy_repo")),
        "repository": full_repo_name(pointer.get("repository")),
        "github": full_repo_name(links.get("github")),
        "github_pending": full_repo_name(links.get("github_pending")),
        "github_legacy": full_repo_name(links.get("github_legacy")),
        "rename_target": full_repo_name(rename.get("target")),
    }
    return {
        "source_repo": source_repo, **declarations,
        "declared_repo_names": sorted({x for x in declarations.values() if x}),
        "catalog_name": catalog.get("name") or pointer.get("name"),
        "catalog_status": catalog.get("status") or pointer.get("status"),
        "catalog_version": pointer.get("version"),
        "metamodel_version": pointer.get("metamodel_version"),
        "conformance_status": pointer.get("conformance_status"),
    }


def classify_record(canonical_exists, legacy_candidates, pointer_found,
                    entity_match, allocation_pin, viewer_pin, pointer_status=None):
    issues = []
    if not canonical_exists:
        issues.append("canonical_repository_not_found_in_public_inventory")
        if legacy_candidates:
            issues.append("legacy_repository_candidate_found")
    if not pointer_found:
        pointer_issue = {
            "missing": "pointer_file_not_found",
            "parse_error": "pointer_yaml_parse_error",
        }.get(pointer_status, "pointer_not_available")
        issues.append(pointer_issue)
    if entity_match is False:
        issues.append("graph_entity_not_found_in_pointer")
    if allocation_pin and viewer_pin and allocation_pin.lstrip("v") != viewer_pin.lstrip("v"):
        issues.append("allocation_pin_differs_from_viewer_root_pin")
    if not canonical_exists or not pointer_found or entity_match is False:
        return "blocked", issues
    if issues:
        return "warning", issues
    return "unknown", ["semantic_conformance_not_run"]


def summarize_catalogs(catalogs, viewer_pin):
    counts = Counter(x["portal_state"] for x in catalogs)
    pin_values = [x.get("allocation_root_model_version") for x in catalogs]
    comparable = [pin for pin in pin_values if pin and viewer_pin]
    return {
        "catalog_references": len(catalogs),
        "canonical_repositories_present": sum(bool(x["canonical_repository_present"]) for x in catalogs),
        "canonical_repositories_missing": sum(not x["canonical_repository_present"] for x in catalogs),
        "legacy_candidates": sum(bool(x["legacy_candidates"]) for x in catalogs),
        "pointers_parsed": sum(bool(x["pointer_found"]) for x in catalogs),
        "allocation_pin_matches_viewer": sum(
            pin.lstrip("v") == viewer_pin.lstrip("v") for pin in comparable
        ),
        "allocation_pin_differs_from_viewer": sum(
            pin.lstrip("v") != viewer_pin.lstrip("v") for pin in comparable
        ),
        "allocation_pin_comparisons_unavailable": len(catalogs) - len(comparable),
        "portal_states": dict(sorted(counts.items())),
    }


def build_inventory(client):
    graph_file = client.get_file(ORG, VIEWER_REPO, GRAPH_PATH)
    if not graph_file:
        raise RuntimeError("Required viewer graph not found")
    graph = json.loads(graph_file["content"])
    root_version_file = client.get_file(ORG, ROOT_MODEL_REPO, "VERSION")
    root_model_file = client.get_file(ORG, ROOT_MODEL_REPO, "model/opendeam-model.yaml")
    portal_readme_file = client.get_file("OpenDEA", "opendea.github.io", "README.md")
    if not root_version_file:
        raise RuntimeError("Required root model VERSION file not found")
    if not root_model_file:
        raise RuntimeError("Required root model definition not found")
    entities = graph.get("entities")
    if not isinstance(entities, list):
        raise RuntimeError("Viewer graph has no entities array")
    relationships = graph.get("relationships")
    if not isinstance(relationships, list):
        raise RuntimeError("Viewer graph has no relationships array")

    repos = client.list_org_repositories()
    repo_by_name = {r.get("name"): r for r in repos}
    catalog_names = sorted(n for n in repo_by_name if n and n.startswith("dea-catalog-"))

    # Scan all catalog repositories so explicit legacy/canonical aliases can be resolved.
    sources, pointer_by_repo, pointer_source_by_repo = [], {}, {}
    for name in catalog_names:
        repo_meta = repo_by_name[name]
        branch = repo_meta.get("default_branch") or "main"
        file_data = client.get_file(ORG, name, POINTER_PATH, branch)
        if not file_data:
            source = {
                "repository": f"{ORG}/{name}", "path": POINTER_PATH, "ref": branch,
                "blob_sha": None,
                "url": f"https://github.com/{ORG}/{name}/blob/{branch}/{POINTER_PATH}",
                "pointer": None, "identity": None, "allocation_entities": [],
                "parse_error": None, "status": "missing",
            }
            sources.append(source)
            pointer_source_by_repo[name] = source
            continue
        try:
            pointer = parse_pointer(file_data["content"])
            source = {
                "repository": f"{ORG}/{name}", "path": POINTER_PATH, "ref": branch,
                "blob_sha": file_data.get("sha"),
                "url": file_data.get("html_url") or f"https://github.com/{ORG}/{name}/blob/{branch}/{POINTER_PATH}",
                "pointer": pointer, "identity": pointer_identity(pointer, f"{ORG}/{name}"),
                "allocation_entities": allocation_entities(pointer), "parse_error": None,
                "status": "parsed",
            }
            pointer_by_repo[name] = source
        except (ValueError, yaml.YAMLError) as exc:
            source = {"repository": f"{ORG}/{name}", "path": POINTER_PATH,
                      "ref": branch, "blob_sha": file_data.get("sha"),
                      "url": file_data.get("html_url"), "pointer": None,
                      "identity": None, "allocation_entities": [],
                      "parse_error": str(exc), "status": "parse_error"}
        sources.append(source)
        pointer_source_by_repo[name] = source

    alias_index = {}
    for source in sources:
        identity = source.get("identity")
        if identity:
            for declared in identity["declared_repo_names"]:
                alias_index.setdefault(declared, []).append(source)

    grouped = {}
    for entity in entities:
        name = entity.get("catalog_repo")
        if name:
            grouped.setdefault(name, []).append(entity)

    viewer_pin = graph.get("opendeam_model_pin")
    readme_text = portal_readme_file.get("content", "") if portal_readme_file else ""
    readme_counts = re.search(r"(\d+)\s+entities,\s*(\d+)\s+relationships", readme_text, re.IGNORECASE)
    readme_claim = ({"entity_count": int(readme_counts.group(1)), "relationship_count": int(readme_counts.group(2)),
                    "repository": "OpenDEA/opendea.github.io", "path": "README.md", "ref": "main",
                    "blob_sha": portal_readme_file.get("sha"),
                    "url": "https://github.com/OpenDEA/opendea.github.io/blob/main/README.md"}
                   if readme_counts and portal_readme_file else None)
    catalogs = []
    for short_name, graph_items in sorted(grouped.items()):
        declared = f"{ORG}/{short_name}"
        canonical = repo_by_name.get(short_name)
        source = pointer_by_repo.get(short_name)
        legacy = [s for s in alias_index.get(declared, [])
                  if s["repository"] != declared
                  and s.get("identity", {}).get("catalog_repo") == declared]
        if source is None and legacy:
            source = legacy[0]
        elif source is None:
            source = pointer_source_by_repo.get(short_name)

        pointer = source.get("pointer") if source else None
        allocations = source.get("allocation_entities", []) if source else []
        graph_ids = sorted({e.get("entity_id") for e in graph_items if e.get("entity_id")})
        matched = [a for a in allocations if a.get("entity_id") in graph_ids]
        entity_match = bool(matched) if pointer else None
        allocation = matched[0] if matched else {}
        allocation_pin = allocation.get("version")
        legacy_names = sorted({s["repository"] for s in legacy})
        state, issues = classify_record(bool(canonical), legacy_names, bool(pointer),
                                        entity_match, allocation_pin, viewer_pin,
                                        source.get("status") if source else None)
        if source and pointer and source["repository"] != declared:
            issues.append("pointer_source_is_legacy_repository")
            if state == "unknown":
                state = "warning"
        identity = source.get("identity") if source else {}
        summary_projection = next((e.get("catalog_summary") for e in graph_items
                                    if isinstance(e.get("catalog_summary"), dict)), None)
        catalogs.append({
            "declared_repository": declared,
            "declared_repository_url": f"https://github.com/{declared}",
            "graph_entity_ids": graph_ids,
            "graph_entity_names": sorted({e.get("display_name") for e in graph_items if e.get("display_name")}),
            "graph_layers": sorted({e.get("layer") for e in graph_items if e.get("layer")}),
            "graph_dimensions": sorted({e.get("dimension") for e in graph_items if e.get("dimension")}),
            "graph_allocation_statuses": sorted({e.get("status") for e in graph_items if e.get("status")}),
            "catalog_name": (identity or {}).get("catalog_name") or (summary_projection or {}).get("catalog_name"),
            "catalog_status": (identity or {}).get("catalog_status"),
            "catalog_version": (identity or {}).get("catalog_version"),
            "metamodel_version": (identity or {}).get("metamodel_version"),
            "conformance_status": (identity or {}).get("conformance_status"),
            "allocation_entity_ids": sorted({a.get("entity_id") for a in matched if a.get("entity_id")}),
            "allocation_root_model_version": allocation_pin,
            "allocation_class_aliases": sorted({a.get("class_alias") for a in matched if a.get("class_alias")}),
            "allocation_layers": sorted({a.get("layer") for a in matched if a.get("layer")}),
            "allocation_dimensions": sorted({a.get("dimension") for a in matched if a.get("dimension")}),
            "canonical_repository_present": bool(canonical),
            "canonical_repository": ({
                "name": declared, "default_branch": canonical.get("default_branch"),
                "updated_at": canonical.get("updated_at"), "pushed_at": canonical.get("pushed_at"),
                "archived": canonical.get("archived"), "html_url": canonical.get("html_url"),
            } if canonical else None),
            "identity_state": ("canonical_repository_present" if canonical else
                               "legacy_repository_candidate" if legacy_names else
                               "canonical_repository_not_found"),
            "legacy_candidates": legacy_names,
            "pointer_found": bool(pointer),
            "pointer_source": ({
                "repository": source["repository"], "path": source["path"],
                "ref": source["ref"], "blob_sha": source.get("blob_sha"),
                "url": source.get("url"), "status": source["status"],
                "parse_error": source.get("parse_error"),
            } if source else None),
            "catalog_summary_projection": summary_projection,
            "portal_state": state,
            "semantic_conformance": "not_run",
            "issues": issues,
        })

    summary = summarize_catalogs(catalogs, viewer_pin)
    return {
        "schema_version": "1.0.0",
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "source": {
            "viewer_graph": {"repository": f"{ORG}/{VIEWER_REPO}", "path": GRAPH_PATH,
                             "ref": "main", "blob_sha": graph_file.get("sha"),
                             "url": f"https://github.com/{ORG}/{VIEWER_REPO}/blob/main/{GRAPH_PATH}"},
            "viewer_root_model_pin": viewer_pin,
            "root_model_repository": graph.get("opendeam_model_repo"),
            "root_model_version_file": ({
                "repository": f"{ORG}/{ROOT_MODEL_REPO}", "path": "VERSION", "ref": "main",
                "blob_sha": root_version_file.get("sha"),
                "declared_version": root_version_file.get("content", "").strip(),
                "url": f"https://github.com/{ORG}/{ROOT_MODEL_REPO}/blob/main/VERSION",
            } if root_version_file else None),
            "root_model_definition": ({
                "repository": f"{ORG}/{ROOT_MODEL_REPO}",
                "path": "model/opendeam-model.yaml", "ref": "main",
                "blob_sha": root_model_file.get("sha"),
                "url": f"https://github.com/{ORG}/{ROOT_MODEL_REPO}/blob/main/model/opendeam-model.yaml",
            } if root_model_file else None),
            "portal_readme_claim": readme_claim,
            "relationship_count_discrepancy": ({"viewer_graph": len(relationships),
                "portal_readme": readme_claim["relationship_count"],
                "difference": readme_claim["relationship_count"] - len(relationships)}
                if readme_claim else None),
            "metamodel_version": graph.get("metamodel_version"),
            "entity_count": len(entities),
            "relationship_count": len(relationships),
            "catalog_pointer_sources_scanned": len(catalog_names),
            "catalog_pointer_files_found": sum(s["status"] != "missing" for s in sources),
            "catalog_pointer_files_parsed": sum(s["status"] == "parsed" for s in sources),
            "catalog_pointer_files_missing": sum(s["status"] == "missing" for s in sources),
            "catalog_pointer_parse_failures": sum(s["status"] == "parse_error" for s in sources),
            "catalog_repositories_discovered_in_org": len(catalog_names),
        },
        "summary": summary,
        "catalogs": catalogs,
        "pointer_sources": [{"repository": s["repository"], "path": s["path"],
                             "ref": s["ref"], "blob_sha": s.get("blob_sha"),
                             "url": s.get("url"), "status": s["status"],
                             "parse_error": s.get("parse_error")}
                            for s in sources],
    }


def markdown_report(data):
    root_version = (data.get("source", {}).get("root_model_version_file") or {}).get("declared_version", "unavailable")
    readme_claim = data.get("source", {}).get("portal_readme_claim") or {}
    relationship_delta = (data.get("source", {}).get("relationship_count_discrepancy") or {}).get("difference", "unknown")
    s = data["summary"]
    lines = [
        "# OpenDEA Repository and Publication Reconciliation", "",
        f"> Generated: {data['generated_at']}", "",
        "## Source baseline", "",
        f"- Viewer graph: {data['source']['viewer_graph']['repository']}/{data['source']['viewer_graph']['path']}",
        f"- Viewer graph blob: {data['source']['viewer_graph'].get('blob_sha') or 'unavailable'}",
        f"- Root-model pin declared by graph: {data['source']['viewer_root_model_pin'] or 'not declared'}",
        f"- Metamodel version declared by graph: {data['source']['metamodel_version'] or 'not declared'}",
        f"- Entities / relationships: **{data['source']['entity_count']} / {data['source']['relationship_count']}**", "",
        f"- Root VERSION file: **{root_version}**",
        f"- Portal README claim: **{readme_claim.get('entity_count', 'unknown')} entities / {readme_claim.get('relationship_count', 'unknown')} relationships**",
        f"- README vs viewer graph relationship difference: **{relationship_delta}**", "",
        "## Summary", "",
        f"- Catalog references: **{s['catalog_references']}**",
        f"- Canonical repositories present: **{s['canonical_repositories_present']}**",
        f"- Canonical repositories not found in public inventory: **{s['canonical_repositories_missing']}**",
        f"- Legacy candidates: **{s['legacy_candidates']}**",
        f"- Pointer files parsed: **{s['pointers_parsed']}**",
        f"- Allocation pins equal viewer root pin: **{s['allocation_pin_matches_viewer']}**",
        f"- Allocation pins differ from viewer root pin: **{s['allocation_pin_differs_from_viewer']}**",
        f"- Allocation pin comparisons unavailable: **{s['allocation_pin_comparisons_unavailable']}**",
        "- Semantic conformance checks run: **0** (not performed by this inventory pipeline)", "",
        "## Inventory", "",
        "| Catalog repository | Catalog | Entity | Catalog state | Root pin | Identity | Portal state |",
        "|---|---|---|---|---|---|---|",
    ]
    for item in data["catalogs"]:
        lines.append("| " + " | ".join([
            item["declared_repository"],
            item.get("catalog_name") or "—",
            ", ".join(item.get("allocation_entity_ids") or item["graph_entity_ids"]),
            item.get("catalog_status") or "unknown",
            item.get("allocation_root_model_version") or "—",
            item["identity_state"], item["portal_state"],
        ]) + " |")
    lines.extend(["", "## Discrepancies", ""])
    flagged = [x for x in data["catalogs"] if x["issues"]]
    for item in flagged:
        lines.append(f"### {item['declared_repository']}")
        lines.append(f"- Portal state: **{item['portal_state']}**")
        lines.append("- Issues: " + ", ".join(item["issues"]))
        if item["legacy_candidates"]:
            lines.append("- Legacy candidates: " + ", ".join(item["legacy_candidates"]))
        if item["pointer_source"]:
            lines.append("- Pointer source: " + item["pointer_source"]["url"])
        lines.append("")
    lines.extend([
        "## Interpretation", "",
        "unknown means identity and declaration checks found no discrepancy, but semantic conformance has not been run. "
        "warning indicates a known discrepancy. blocked means the canonical repository, pointer or entity allocation "
        "could not be established.",
        "",
        "The viewer graph is a discovery projection, not the authority for catalog lifecycle or semantic conformance. "
        "Catalog lifecycle is read from the owning pointer. Existence does not imply population or conformance.",
        "",
        "No upstream model or catalog files were modified.", "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="data/reconciliation")
    args = parser.parse_args()
    inventory = build_inventory(GitHubClient())
    inventory_json = json.dumps(inventory, indent=2, ensure_ascii=False) + "\n"
    report_markdown = markdown_report(inventory)
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "repository-inventory.json").write_text(inventory_json, encoding="utf-8")
    (out / "repository-reconciliation.md").write_text(report_markdown, encoding="utf-8")
    print(json.dumps(inventory["summary"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
