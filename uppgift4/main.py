import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from uppgift2.undirected_graph import UndirectedGraph
from uppgift2.directed_graph import DirectedGraph
from dijkstra import DijkstraSP


def demo_undirected():
    print("-------------Dijkstra på oriktad graf-------------")
    g = UndirectedGraph(9)
    
    # Lägg till bågar med olika vikter
    g.add_edge(0, 1, 4.0)
    g.add_edge(0, 2, 2.0)
    g.add_edge(1, 3, 5.0)
    g.add_edge(2, 3, 1.0)
    g.add_edge(2, 4, 8.0)
    g.add_edge(3, 5, 3.0)
    g.add_edge(4, 5, 2.0)
    g.add_edge(4, 6, 6.0)
    g.add_edge(5, 7, 4.0)
    g.add_edge(6, 7, 1.0)
    g.add_edge(6, 8, 3.0)
    g.add_edge(7, 8, 2.0)
    
    dijkstra = DijkstraSP(g, 0)
    
    print("\nKortaste vägar från nod 0:")
    for v in range(g.total_nodes):
        if dijkstra.has_path_to(v):
            print(f"  Till nod {v}: avstånd = {dijkstra.distance_to(v):.1f}, väg = {dijkstra.path_to(v)}")
        else:
            print(f"  Till nod {v}: ingen väg")
    
    print("\nIterator över väg 0->5:")
    for node in dijkstra.path_iterator(5):
        print(f"  -> {node}", end="")
    print(f" (totalt avstånd: {dijkstra.distance_to(5):.1f})")


def demo_directed():
    print("\n-------------Dijkstra på riktad graf-------------")
    g = DirectedGraph(9)
    
    # Lägg till riktade bågar med olika vikter
    g.add_edge(0, 1, 3.0)
    g.add_edge(0, 3, 7.0)
    g.add_edge(1, 2, 2.0)
    g.add_edge(1, 4, 6.0)
    g.add_edge(2, 5, 4.0)
    g.add_edge(3, 4, 1.0)
    g.add_edge(3, 6, 5.0)
    g.add_edge(4, 5, 3.0)
    g.add_edge(4, 7, 8.0)
    g.add_edge(5, 8, 2.0)
    g.add_edge(6, 7, 4.0)
    g.add_edge(7, 8, 1.0)
    
    dijkstra = DijkstraSP(g, 0)
    
    print("\nKortaste vägar från nod 0:")
    for v in range(g.total_nodes):
        if dijkstra.has_path_to(v):
            print(f"  Till nod {v}: avstånd = {dijkstra.distance_to(v):.1f}, väg = {dijkstra.path_to(v)}")
        else:
            print(f"  Till nod {v}: ingen väg")


def demo_no_weights():
    print("\n-------------Dijkstra utan vikter (vikt = 1.0)-------------")
    g = UndirectedGraph(9)
    
    # Lägg till bågar utan vikter (standard = 1.0)
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(1, 4)
    g.add_edge(2, 5)
    g.add_edge(3, 6)
    g.add_edge(4, 5)
    g.add_edge(4, 7)
    g.add_edge(5, 8)
    g.add_edge(6, 7)
    g.add_edge(7, 8)
    
    dijkstra = DijkstraSP(g, 0)
    
    print("\nKortaste vägar från nod 0:")
    for v in range(g.total_nodes):
        if dijkstra.has_path_to(v):
            print(f"  Till nod {v}: avstånd = {dijkstra.distance_to(v):.1f}, väg = {dijkstra.path_to(v)}")


if __name__ == '__main__':
    demo_undirected()
    demo_directed()
    demo_no_weights()
