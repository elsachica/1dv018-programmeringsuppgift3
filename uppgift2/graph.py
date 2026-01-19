class Graph:
    def __init__(self: Graph, v: int) -> None:
        self.al = [[] for _ in range(v)]

    @property
    def total_nodes(self: Graph) -> int:
        return len(self.al)
    
    def total_edges(self: Graph) -> int:
        raise NotImplementedError()
    
    def degree(self:Graph, v:int) -> int:
        return len(self.al[v])
    
    def add_edge(self: Graph, v: int, w:int, weight=1.0) -> None:
        raise NotImplementedError()
    
    def remove_edge(self: Graph, v:int, w:int) -> None:
        raise NotImplementedError()
    
    def nodes(self: Graph):
        for i in range(len(self.al)):
            yield i
    
    def edges(self: Graph):
        for v, neighbours in enumerate(self.al):
            for w, weight in neighbours:
                yield (v, w, weight)

    def adjacency(self: Graph, v:int):
        for w, weight in self.al[v]:
            yield (w, weight)
    
    def __str__(self):
        result = ""
        for i, neighbours in enumerate(self.al):
            neigh_str = ", ".join(f"{n}(w={w})" for n, w in neighbours)
            result += f"{i}: [{neigh_str}]\n"
        return result