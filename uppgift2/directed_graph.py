from .graph import Graph

class DirectedGraph(Graph):
    def add_edge(self: Graph, src:int, dst:int, weight=1.0) -> None:
        self.al[src].append((dst, weight))
    
    def remove_edge(self, src, dst):
        for edge in self.al[src]:
            if edge[0] == dst:
                self.al[src].remove(edge)
                break
    
    @property
    def total_edges(self: Graph) -> int:
        return sum(len(l) for l in self.al)
