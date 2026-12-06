(function () {
  "use strict";

  const inventoryPath = "data/reconciliation/repository-inventory.json";
  const records = [];
  const menuToggle = document.getElementById("menu-toggle");
  const siteNav = document.getElementById("site-nav");
  const searchInput = document.getElementById("catalog-search");
  const stateFilter = document.getElementById("state-filter");
  const rowsContainer = document.getElementById("inventory-rows");
  const emptyMessage = document.getElementById("inventory-empty");
  const errorMessage = document.getElementById("inventory-error");
  const countMessage = document.getElementById("inventory-count");
  const provenanceMessage = document.getElementById("inventory-provenance");

  function textCell(value) {
    const cell = document.createElement("td");
    cell.textContent = value || "—";
    return cell;
  }

  function githubLink(value, label) {
    const link = document.createElement("a");
    let parsed;
    try {
      parsed = new URL(value);
    } catch {
      return document.createTextNode(label);
    }
    if (parsed.protocol !== "https:" || parsed.hostname !== "github.com") {
      return document.createTextNode(label);
    }
    link.href = parsed.href;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = label;
    return link;
  }

  function appendText(parent, value, className) {
    const element = document.createElement("span");
    if (className) element.className = className;
    element.textContent = value || "—";
    parent.appendChild(element);
    return element;
  }

  function appendCatalogNameCell(row, record) {
    const cell = document.createElement("td");
    cell.appendChild(githubLink(record.declared_repository_url, record.declared_repository));
    if (record.catalog_name) appendText(cell, record.catalog_name, "record-subline");
    appendText(
      cell,
      record.canonical_repository_present ? "Repository present" : "Canonical repository not found",
      "small-state"
    );
    row.appendChild(cell);
  }

  function appendStateCell(row, state) {
    const cell = document.createElement("td");
    const pill = document.createElement("span");
    const knownState = ["blocked", "warning", "unknown"].includes(state) ? state : "unknown";
    pill.className = "status-pill status-" + knownState;
    pill.textContent = knownState.charAt(0).toUpperCase() + knownState.slice(1);
    cell.appendChild(pill);
    row.appendChild(cell);
  }

  function appendPointerCell(row, pointerSource) {
    const cell = document.createElement("td");
    if (pointerSource && pointerSource.status === "parsed" && pointerSource.url) {
      cell.appendChild(githubLink(pointerSource.url, "View pointer ↗"));
    } else if (pointerSource && pointerSource.status === "missing") {
      cell.textContent = "Pointer file not found";
    } else if (pointerSource && pointerSource.status === "parse_error") {
      cell.textContent = "Pointer YAML could not be parsed";
    } else {
      cell.textContent = "Pointer unavailable";
    }
    row.appendChild(cell);
  }

  function createRecordRow(record) {
    const row = document.createElement("tr");
    const searchText = [
      record.declared_repository,
      record.catalog_name,
      ...(record.graph_entity_names || []),
      ...(record.graph_entity_ids || []),
      record.catalog_status,
    ].filter(Boolean).join(" ").toLowerCase();
    row.dataset.search = searchText;
    row.dataset.state = record.portal_state || "unknown";

    appendCatalogNameCell(row, record);
    const entities = document.createElement("td");
    entities.textContent = (record.graph_entity_names || []).join(", ") ||
      (record.graph_entity_ids || []).join(", ") || "No graph entity name";
    if (record.graph_entity_names && record.graph_entity_ids) {
      appendText(entities, record.graph_entity_ids.join(", "), "record-subline");
    }
    row.appendChild(entities);
    row.appendChild(textCell(record.catalog_status || "Not reported by pointer"));
    row.appendChild(textCell(record.allocation_root_model_version || "Unavailable"));
    appendStateCell(row, record.portal_state);
    appendPointerCell(row, record.pointer_source);
    return row;
  }

  function filterRecords() {
    const query = (searchInput.value || "").trim().toLowerCase();
    const state = stateFilter.value;
    let visibleCount = 0;
    rowsContainer.querySelectorAll("tr[data-search]").forEach(function (row) {
      const matches = (!query || row.dataset.search.includes(query)) &&
        (!state || row.dataset.state === state);
      row.hidden = !matches;
      if (matches) visibleCount += 1;
    });
    countMessage.textContent = "Showing " + visibleCount + " of " + records.length + " references";
    emptyMessage.hidden = visibleCount > 0;
  }

  function formatGeneratedAt(value) {
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) return value || "Unknown";
    return date.toLocaleString(undefined, {
      dateStyle: "medium",
      timeStyle: "short",
      timeZone: "UTC",
    }) + " UTC";
  }

  function showSummary(inventory) {
    const source = inventory.source || {};
    const summary = inventory.summary || {};
    document.getElementById("relationship-count").textContent = source.relationship_count ?? "—";
    document.getElementById("inventory-reference-count").textContent = summary.catalog_references ?? "—";
    document.getElementById("inventory-generated-at").textContent = formatGeneratedAt(inventory.generated_at);
    document.getElementById("model-version").textContent =
      (source.root_model_version_file && source.root_model_version_file.declared_version) ||
      source.viewer_root_model_pin || "not recorded";
    document.getElementById("summary-references").textContent = summary.catalog_references ?? "—";
    document.getElementById("summary-present").textContent = summary.canonical_repositories_present ?? "—";
    document.getElementById("summary-pointers").textContent = summary.pointers_parsed ?? "—";
    document.getElementById("summary-pin-differences").textContent =
      summary.allocation_pin_differs_from_viewer ?? "—";

    const graph = source.viewer_graph || {};
    const discrepancy = source.relationship_count_discrepancy;
    const parts = [];
    if (graph.url && graph.blob_sha) {
      parts.push("Viewer graph source: ");
      const link = githubLink(graph.url, graph.repository + "/" + graph.path);
      if (link.nodeType === Node.ELEMENT_NODE) parts.push(link);
      else parts.push(document.createTextNode(graph.repository + "/" + graph.path));
      parts.push(document.createTextNode(" · blob " + graph.blob_sha));
    }
    if (source.entity_count != null && source.relationship_count != null) {
      parts.push(document.createTextNode(
        " · " + source.entity_count + " graph entities / " + source.relationship_count + " graph relationships"
      ));
    }
    if (discrepancy) {
      parts.push(document.createTextNode(
        " · portal README relationship claim differs by " + discrepancy.difference
      ));
    }
    parts.push(document.createTextNode(" · schema " + (inventory.schema_version || "unknown")));
    provenanceMessage.replaceChildren(...parts);
  }

  function renderInventory(inventory) {
    records.splice(0, records.length, ...(inventory.catalogs || []));
    showSummary(inventory);
    rowsContainer.replaceChildren();
    records.forEach(function (record) {
      rowsContainer.appendChild(createRecordRow(record));
    });
    errorMessage.hidden = true;
    filterRecords();
  }

  async function loadInventory() {
    try {
      const response = await fetch(inventoryPath, { cache: "no-cache" });
      if (!response.ok) throw new Error("Inventory request returned " + response.status);
      renderInventory(await response.json());
    } catch {
      errorMessage.hidden = false;
      countMessage.textContent = "Inventory unavailable";
      rowsContainer.replaceChildren();
      const row = document.createElement("tr");
      const cell = document.createElement("td");
      cell.colSpan = 6;
      cell.className = "table-message";
      cell.textContent = "The generated repository inventory could not be loaded.";
      row.appendChild(cell);
      rowsContainer.appendChild(row);
      document.getElementById("inventory-reference-count").textContent = "—";
      document.getElementById("inventory-generated-at").textContent = "Inventory unavailable";
      document.getElementById("model-version").textContent = "see root model source";
    }
  }

  if (menuToggle && siteNav) {
    menuToggle.addEventListener("click", function () {
      const open = menuToggle.getAttribute("aria-expanded") !== "true";
      menuToggle.setAttribute("aria-expanded", String(open));
      siteNav.classList.toggle("is-open", open);
    });
    siteNav.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        menuToggle.setAttribute("aria-expanded", "false");
        siteNav.classList.remove("is-open");
      }
    });
  }

  if (searchInput) searchInput.addEventListener("input", filterRecords);
  if (stateFilter) stateFilter.addEventListener("change", filterRecords);
  loadInventory();
}());
