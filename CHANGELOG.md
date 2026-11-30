# Changelog

Versions follow [SemVer](https://semver.org/) for the package as a whole:
major = a new deliverable or a change of direction, minor = more coverage,
patch = corrections.

## [2.1.1] - 2026-11-30

The site relocates to the OpenDEA org and becomes its root pages site.

### Changed

- Published from the `OpenDEA/opendea.github.io` repository, so the plan now
  serves at <https://opendea.github.io/> and the prototype at
  <https://opendea.github.io/prototype.html> (previously
  `technehub-labs.github.io/dea-web-viewer-ux-plan/`).
- README, page footer link and the hero eyebrow updated to the new home;
  the page header brand now leads with OpenDEA.
- Local folder (`dea-web-viewer-ux-plan`) and the NAS mirror bare repo keep
  their names — only the origin remote and Pages location moved.
- The former `technehub-labs/dea-web-viewer-ux-plan` repository is retired.

## [2.1.0] - 2026-11-30

The plan document rebuilt on the token system, with the same light
professional language as the prototype.

### Added

- `plan.css` + `js/plan.js` — page layout and interactions on tokens.css/ui.css:
  - Sticky header with scroll-spy navigation and a reading-progress bar.
  - **Interactive finding cards** — severity filter chips, hover lift, per-card
    evidence lightbox.
  - **Tabbed strategy cards** (Overview / Mockup / Walkthrough) with schematic
    light-theme mockups: three-shell responsive set, semantic-zoom ladder,
    fit before/after, guided starts, real path chips, inspector drawer +
    mobile sheet, viewpoint cards and share URL.
  - **Breakpoint explorer** — device switcher driving schematic shells and a
    per-breakpoint spec, above the full responsive contract table.
  - **Design-system showcase** — semantic colour swatches, Geist type
    specimens, live UI-kit components, and the token guarantees table.
  - **Live prototype embed** — the real prototype in a device frame
    (desktop / tablet / mobile), lazy-loaded, with animated frame resizing.
  - Animated counters, reveal-on-scroll; everything honours
    `prefers-reduced-motion`.

### Changed

- Narrative reordered for flow: problem → strategy → contract → system →
  live demo → roadmap → metrics, with a linked flow strip under the hero.
- Roadmap items now carry "in prototype" badges where the prototype already
  demonstrates the work.
- README updated to describe the new plan page; "next step" is now
  implementation PRs against `dea-web-viewer`.

## [2.0.0] - 2026-11-24

Direction set for this version: white background, one consistent palette, a
corporate layout, intuitive controls and dialogs, a modern type scheme, and
design tokens as the single source of truth. Responsive behaviour is a
requirement, not a phase.

### Added

- **Design tokens** (`tokens.css`): primitives, semantic roles (surfaces, text,
  brand, status, layers, relationships, canvas), typography, spacing, control
  sizes, shell dimensions, radius, elevation, motion, stacking. Contrast is
  verified per token (text ≥ 4.5:1, lines ≥ 3:1 on white).
- **Type scheme**: Geist + Geist Mono, self-hosted variable fonts.
- **UI kit** (`ui.css`): buttons, icon buttons, filter chips, alias tags,
  status badges, fields, segmented control, switch, tabs, cards, rows, key-value
  lists, tables, bars, empty states, modal dialogs, command palette, bottom
  sheets, anchored menus, toasts and tooltips — built only from tokens.
- **Interactive prototype** (`prototype.html`) on the real synced metamodel:
  - Responsive shell: labelled rail on desktop, compact rail on tablet, bottom
    tab bar and sheets on mobile. All six views are reachable at every width.
  - White canvas: per-lane layout that re-flows to maximise fit, orthogonal
    edge routing through gutters, fit-on-load, pan / scroll-zoom / pinch,
    minimap, and semantic zoom (overview → names → detail).
  - Inspector (overlay drawer on desktop, bottom sheet on mobile) with
    Overview, Relations, Impact and Catalog tabs; impact trace on the canvas.
  - Command palette (⌘K or `/`) for entities, views and actions; export
    (SVG, PNG, JSON, PlantUML); share dialog; keyboard shortcuts; legend;
    layer and membership filters with undo.
  - Matrix, Traceability (opens on a real path; suggests alternatives when no
    path exists), Coverage, Catalogs and Viewpoints views.
  - The URL is the source of truth: view, selection, trace, filters, zoom and
    dialogs survive a reload.
- `tools/build-assets.py` to regenerate model data and icons from a
  `dea-web-viewer` checkout.

### Fixed

- Plan: the Coverage finding (F-10) said 60 planned entities; the model has 66.

### Not yet in this version

- The plan document (`index.html`) still uses the 1.0.0 layout and has not
  been restyled onto the tokens.

## [1.0.0] - 2026-11-23

- Audit of the live viewer with evidence: 10 findings (3 P0), among them two
  views unreachable by mouse at every tested width, no layout below desktop,
  and deep links that never restore the view.
- Five strategies with mockups and walkthroughs, a responsive blueprint, a
  three-phase roadmap and acceptance metrics.
