"""Obsidian-style interactive graph with pyvis (vis-network under the hood).

Run:  python examples/pyvis_demo.py   ->  output/pyvis.html

- Direction: arrows on edges.
- Weight:    edge thickness (value=) plus the number in the hover tooltip.
- Size:      node size scales with how many edges touch it (like Obsidian).
"""

from pathlib import Path

from pyvis.network import Network

from curly_graph.sample import build_sample_graph

OUT = Path("output")
OUT.mkdir(exist_ok=True)

graph = build_sample_graph()

net = Network(
    height="800px",
    width="100%",
    directed=True,
    bgcolor="#1e1e1e",
    font_color="#dddddd",
    cdn_resources="in_line",  # self-contained HTML, no internet needed
)

for node in graph.nodes:
    net.add_node(node, label=node, value=graph.degree(node) + 1)

for source, target, data in graph.edges(data=True):
    net.add_edge(
        source,
        target,
        value=data["weight"],  # drives edge thickness
        title=f'{data["relation"]} (weight {data["weight"]})',  # hover text
        label=data["relation"],
    )

net.force_atlas_2based()  # physics layout that looks closest to Obsidian
# set_options() replaces the options above, so re-apply physics here via JSON.
net.set_options(
    """
    {
      "nodes": {"scaling": {"min": 10, "max": 35}, "font": {"size": 14}},
      "edges": {
        "scaling": {"min": 1, "max": 8, "label": {"enabled": false}},
        "font": {"size": 11, "strokeWidth": 0, "align": "middle"},
        "color": {"inherit": "from"},
        "smooth": {"type": "continuous"}
      },
      "physics": {
        "solver": "forceAtlas2Based",
        "forceAtlas2Based": {"gravitationalConstant": -80, "springLength": 160},
        "stabilization": {"iterations": 200, "fit": true}
      },
      "interaction": {"hover": true}
    }
    """
)
net.write_html(str(OUT / "pyvis.html"), notebook=False, open_browser=False)
print("wrote", OUT / "pyvis.html")
