from curly_graph.sample import EDGES, build_sample_graph


def test_sample_graph_is_directed_and_weighted():
    graph = build_sample_graph()
    assert graph.is_directed()
    assert graph.number_of_edges() == len(EDGES)
    assert graph["Python"]["NetworkX"]["weight"] == 9
    # Direction matters: the reverse edge does not exist.
    assert not graph.has_edge("NetworkX", "Python")
