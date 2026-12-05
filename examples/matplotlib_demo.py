"""Static image with NetworkX + matplotlib: good for understanding the basics.

Run:  python examples/matplotlib_demo.py   ->  output/matplotlib.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # render to file, no window needed
import matplotlib.pyplot as plt
import networkx as nx

from curly_graph.sample import build_sample_graph

OUT = Path("output")
OUT.mkdir(exist_ok=True)

graph = build_sample_graph()
pos = nx.spring_layout(graph, seed=7, weight="weight")  # fixed seed = same layout

widths = [data["weight"] * 0.6 for _, _, data in graph.edges(data=True)]
sizes = [600 + 300 * graph.degree(n) for n in graph.nodes]
edge_labels = {(u, v): d["relation"] for u, v, d in graph.edges(data=True)}

fig, ax = plt.subplots(figsize=(11, 8))
nx.draw_networkx_nodes(graph, pos, node_size=sizes, node_color="#7aa2f7", ax=ax)
nx.draw_networkx_labels(graph, pos, font_size=9, ax=ax)
nx.draw_networkx_edges(
    graph,
    pos,
    width=widths,
    arrows=True,  # direction
    arrowsize=20,
    node_size=sizes,  # so arrowheads stop at the node edge
    edge_color="#888888",
    ax=ax,
)
nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels, font_size=7, ax=ax)
ax.set_axis_off()
fig.tight_layout()
fig.savefig(OUT / "matplotlib.png", dpi=120)
print("wrote", OUT / "matplotlib.png")
