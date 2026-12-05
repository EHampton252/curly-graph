# Visualizing knowledge graphs in Python (Obsidian-style)

Goal: see **direction** (arrows), **weight** (edge thickness/labels) and **structure** (force-directed
layout you can drag and hover), like Obsidian's graph view.

Recommended split: model the graph in **NetworkX** (`DiGraph` with a `weight` attribute), and hand it to a
renderer. All demos in `examples/` use the same graph from `src/curly_graph/sample.py`.

## Status key

- **Tried** = installed on Python 3.15.2 in this repo's venv and the demo was opened and checked visually.
- **Not tried** = from web search only; claims are unverified.

## Options

| Option | Output | Direction | Weight | Obsidian-like feel | Status |
|---|---|---|---|---|---|
| **pyvis** (vis-network) | standalone HTML | arrows (`directed=True`) | `value=` scales edge width; tooltip via `title=` | Best: ForceAtlas2 physics, drag, hover, zoom | **Tried** — `examples/pyvis_demo.py` |
| **gravis** (d3 / vis.js / three.js) | standalone HTML | arrows | `size` attr + normalization | Good: d3 force layout, also 3D variants | **Tried, then removed** — see below |
| **NetworkX + matplotlib** | static PNG/SVG | `arrows=True` | `width=` list | None (static) — good for learning basics | **Tried** — `examples/matplotlib_demo.py` |
| **d3graph** | standalone HTML | — | adjacency-matrix weights | Force-directed, pandas-based input | Not tried |
| **dash-cytoscape** | Dash web app | styleable (`target-arrow-shape`) | styleable via data mapping | Interactive; best for building a full app | Not tried |
| **Graphviz** | static image | clear arrows, hierarchical layouts | `penwidth`/labels | None; best for DAGs/ontologies | Not tried |
| **anywidget-graph** | notebook widget / HTML | — | — | Jupyter-oriented | Not tried |
| **Cosma** | single-file HTML from a folder of Markdown | — | — | Ready-made "vault to graph" tool, no Python | Not tried |

Notes on the options not tried: the search results did not confirm dash-cytoscape's exact direction/weight
styling, maintenance status of d3graph/gravis, or Python 3.15 support for them. Check before relying on them.

## What we learned running the demos

- **pyvis 0.3.2** (last release Feb 2023) still works on Python 3.15. Use `write_html(..., notebook=False)`
  rather than `show()` outside Jupyter, and `cdn_resources="in_line"` for a self-contained file.
  Edge labels scale with edge width unless you disable `edges.scaling.label` via `set_options()`.
  Calling `set_options()` replaces earlier physics helpers such as `force_atlas_2based()`, so put physics in the JSON.
- **gravis 0.1.0 was removed from the project.** It works visually, but it imports `pkg_resources`
  (removed in recent setuptools), so it needs `setuptools<81`. `pip-audit` flags setuptools 80.10.2 for
  `PYSEC-2026-3447` (CVE-2026-59890, fixed in 83.0.0) and `GHSA-xmj3-9gf7-h52w` (fixed in 84.1.0).
  gravis's last release was Dec 2021. Policy: never keep a dependency that forces a vulnerable transitive package.
- HTML files opened via `file://` were blocked in the built-in browser; serving `output/` with
  `python -m http.server` worked.

## Sources

- [Graph Visualization in Python (Memgraph)](https://www.memgraph.com/blog/graph-visualization-in-python)
- [Networkx vs cytoscape (Plotly community)](https://community.plotly.com/t/networkx-vs-cytoscape/61430)
- [Visualizing networks in Python (Towards Data Science)](https://towardsdatascience.com/visualizing-networks-in-python-d70f4cbeb259)
- [d3graph docs](https://erdogant.github.io/d3graph/pages/html/index.html)
- [gravis docs](https://robert-haas.github.io/gravis-docs)
- [anywidget-graph (PyPI)](https://pypi.org/project/anywidget-graph/)
- [Cosma via obsidian2cosma (Obsidian forum)](https://forum.obsidian.md/t/share-the-graph-view-and-notes-as-html-page-for-free-with-obsidian2cosma/51070)
- [pyvis on PyPI](https://pypi.org/pypi/pyvis)
