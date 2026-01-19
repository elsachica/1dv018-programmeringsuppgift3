import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from uppgift2.undirected_graph import UndirectedGraph
from uppgift2.directed_graph import DirectedGraph
from search import BFSPaths, DFSPaths

def print_node_relations(graph):
    print("\n----- Relationer mellan noder: -----")
    for i in range(graph.total_nodes):
        neighbors = [n[0] for n in graph.adjacency(i)]
        print(f"{i} -> {neighbors}")

def demo_undirected():
    print("----------------Oriktad graf----------------")
    g = UndirectedGraph(9)
    
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(1, 4)
    g.add_edge(3, 6)
    g.add_edge(2, 5)
    g.add_edge(6, 8)
    g.add_edge(5, 7)
    g.add_edge(5, 8)
    
    print_node_relations(g)
    print(f"\nAntal noder: {g.total_nodes}")
    print(f"Antal bågar: {g.total_edges}")
    
    bfs = BFSPaths(g, 0)
    print("\nBFS från nod 0:")
    print(f"  Väg till nod 8: {bfs.path_to(8)}")
    print(f"  Väg till nod 7: {bfs.path_to(7)}")
    print(f"  Väg till nod 4: {bfs.path_to(4)}")
    
    dfs = DFSPaths(g, 0)
    print("\nDFS från nod 0:")
    print(f"  Väg till nod 8: {dfs.path_to(8)}")
    print(f"  Väg till nod 7: {dfs.path_to(7)}")


def demo_directed():
    print("\n-------------Riktad graf-------------")
    g = DirectedGraph(9)

    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(1, 4)
    g.add_edge(3, 6)
    g.add_edge(2, 5)
    g.add_edge(6, 8)
    g.add_edge(5, 7)
    g.add_edge(5, 8)
    
    print_node_relations(g)
    print(f"\nAntal noder: {g.total_nodes}")
    print(f"Antal bågar: {g.total_edges}")
    
    bfs = BFSPaths(g, 0)
    print("\nBFS från nod 0:")
    print(f"  Väg till nod 8: {bfs.path_to(8)}")
    print(f"  Väg till nod 7: {bfs.path_to(7)}")
    print(f"  Väg till nod 4: {bfs.path_to(4)}")
    
    dfs = DFSPaths(g, 0)
    print("\nDFS från nod 0:")
    print(f"  Väg till nod 8: {dfs.path_to(8)}")
    print(f"  Väg till nod 7: {dfs.path_to(7)}")


if __name__ == '__main__':
    demo_undirected()
    demo_directed()
