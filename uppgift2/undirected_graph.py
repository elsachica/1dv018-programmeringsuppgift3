from .graph import Graph

class UndirectedGraph(Graph):
    def add_edge(self: Graph, v:int, w:int, weight=1.0) -> None:
        self.al[v].append((w, weight))
        self.al[w].append((v, weight))
    
    def remove_edge(self, v, w):
        for edge in self.al[v]:
            if edge[0] == w:
                self.al[v].remove(edge)
                break

        for edge in self.al[w]:
            if edge[0] == v:
                self.al[w].remove(edge)
                break

    
    @property
    def total_edges(self: Graph) -> int:
        return sum(len(l) for l in self.al) // 2