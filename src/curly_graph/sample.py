"""A small directed, weighted sample graph shared by all the visualization demos.

Edges are (source, target, relation, weight). Weight is a 1-10 "strength".
Direction matters: "Python -> NetworkX" reads "Python is used by NetworkX".
"""

import networkx as nx

# (source, target, relation, weight)
EDGES = [
    ("Python", "NetworkX", "powers", 9),
    ("Python", "Pyvis", "powers", 6),
    ("NetworkX", "Knowledge Graph", "models", 8),
    ("Knowledge Graph", "Ontology", "described by", 5),
    ("Knowledge Graph", "Triples", "built from", 9),
    ("Triples", "RDF", "standardized in", 7),
    ("Ontology", "RDF", "expressed in", 4),
    ("Pyvis", "Knowledge Graph", "visualizes", 7),
    ("Obsidian", "Knowledge Graph", "inspires", 3),
]


def build_sample_graph() -> nx.DiGraph:
    """Return the sample knowledge graph as a directed, weighted graph."""
    graph = nx.DiGraph()
    for source, target, relation, weight in EDGES:
        graph.add_edge(source, target, relation=relation, weight=weight)
    return graph
