# DEA Web Viewer — UX Plan & Design Prototype

The root site of the **OpenDEA** org — <https://opendea.github.io/> — published
from the [`OpenDEA/opendea.github.io`](https://github.com/OpenDEA/opendea.github.io)
repository. Design work for the
[DEA Web Viewer](https://technehub-labs.github.io/dea-web-viewer/): the audit
and strategy plan, a token-driven design system, and a clickable prototype of
the modernised viewer. Nothing here changes the viewer itself — it is the
reference for implementing the plan in
[`technehub-labs/dea-web-viewer`](https://github.com/technehub-labs/dea-web-viewer).

**Current version: 2.1.1** — see [CHANGELOG.md](CHANGELOG.md).

## View it

| URL | What it is |
|---|---|
| <https://opendea.github.io/> | The plan — audit, strategies, responsive blueprint, roadmap, metrics |
| <https://opendea.github.io/prototype.html> | The interactive prototype — start here for the design |

Or run the same static files locally. Serve the folder over HTTP (fonts and
embeds need it; opening from `file://` falls back to system fonts):

```bash
cd dea-web-viewer-ux-plan && python3 -m http.server 8791 --bind 127.0.0.1
```

## What's inside

| Path | Role |
|---|---|
| `index.html`, `plan.css`, `js/plan.js` | **The plan** — light professional layout: interactive finding cards, tabbed strategy cards with schematic mockups, breakpoint explorer, design-system showcase, and a live embedded prototype |
| `tokens.css` | **Design tokens** — the single source of truth for colour, type, space, shape, elevation, motion |
| `fonts.css`, `assets/fonts/` | Geist + Geist Mono, self-hosted (SIL OFL 1.1) |
| `ui.css` | UI kit built only from tokens: buttons, chips, tags, badges, fields, tabs, dialogs, sheets, menus, toasts |
| `prototype.html`, `prototype.css`, `js/app-*.js` | The interactive prototype: responsive shell, white canvas, inspector, command palette, dialogs, six views |
| `js/data.js`, `js/icons.js` | Generated — the real synced metamodel, and icon data from the viewer's own lucide version |
| `tools/build-assets.py` | Regenerates the two generated files from a local `dea-web-viewer` checkout |
| `assets/*.png` | Evidence screenshots of the current viewer, captured for the audit |

### The token rule

Components consume **semantic** tokens (`--text-primary`, `--bg-canvas`,
`--brand`, `--layer-3-ink`…), never primitives and never literals. Change a
token in `tokens.css` and the plan, the UI kit and the prototype change
together. Layer hues and their ink colours come from the metamodel's own
published palette; every text token clears 4.5:1 on white and every line or
edge clears 3:1 (figures are noted in the file).

### Keep the data current

The prototype renders the real model (81 entities, 135 relationships). After
the viewer's CI sync pulls a new metamodel:

```bash
python3 -I tools/build-assets.py /path/to/dea-web-viewer
```

## State of the work

- **Done and verified** — tokens, UI kit, the prototype at desktop, tablet and
  phone widths (shell, canvas with semantic zoom, inspector, command palette,
  export/share/shortcuts, six views), and the plan document rebuilt on the
  same tokens: light professional layout, interactive finding cards, tabbed
  strategy cards, a breakpoint explorer, a design-system showcase, and the
  prototype embedded live at three device widths.
- **Next** — port the proven designs into `technehub-labs/dea-web-viewer`
  itself, following the roadmap phases as PRs.

## Licences

Geist and Geist Mono are licensed under the SIL Open Font License 1.1
(`assets/fonts/Geist-OFL.txt`). Icon path data is from
[Lucide](https://lucide.dev) (ISC).
