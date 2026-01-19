from uppgift2.directed_graph import DirectedGraph
from uppgift2.undirected_graph import UndirectedGraph

def test_undirected_graph():
    print("Undirected Graph")
    g = UndirectedGraph(4)
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)

    print("Grafen:")
    print(g)
    print("Antal noder:", g.total_nodes)
    print("Antal bågar:", g.total_edges)
    print("Grad av nod 0:", g.degree(0))
    print("Grannar till nod 0:", list(g.adjacency(0)))
    print("Alla noder:", list(g.nodes()))
    print("Alla bågar:", list(g.edges()))

    g.remove_edge(0, 1)
    print("Efter att ta bort bågen 0-1:")
    print(g)

def test_directed_graph():
    print("\nDirected Graph")
    g = DirectedGraph(4)

    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)

    print("Grafen:")
    print(g)
    print("Antal noder:", g.total_nodes)
    print("Antal bågar:", g.total_edges)
    print("Grannar till nod 0:", list(g.adjacency(0)))
    print("Alla noder:", list(g.nodes()))
    print("Alla bågar:", list(g.edges()))

    g.remove_edge(0, 1)
    print("Efter att ta bort bågen 0->1:")
    print(g)

if __name__ == "__main__":
    test_undirected_graph()
    test_directed_graph()
