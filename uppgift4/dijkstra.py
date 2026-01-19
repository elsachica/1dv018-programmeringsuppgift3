from heapq import heappush, heappop, heapify

class DijkstraSP:    
    def __init__(self, graph, s: int):
        self.graph = graph
        self.s = s
        
        self.edge_to = [None] * graph.total_nodes
        
        self.dist_to = []
        for i in range(graph.total_nodes):
            self.dist_to.append(float('inf'))
        self.dist_to[s] = 0.0
        
        self.pq = []
        heappush(self.pq, (0.0, s))
        
        while self.pq:
            dst, v = heappop(self.pq)
            
            if dst > self.dist_to[v]:
                continue
            
            for neighbor in self.graph.adjacency(v):
                self._relax(v, neighbor)
    
    def _relax(self, v: int, neighbor) -> None:
        if isinstance(neighbor, tuple):
            w = neighbor[0]
            weight = neighbor[1]
        else:
            w = neighbor
            weight = 1.0
        
        if self.dist_to[w] > self.dist_to[v] + weight:
            self.dist_to[w] = self.dist_to[v] + weight
            self.edge_to[w] = v
            
            found = False
            for ix, x in enumerate(self.pq):
                if x[1] == w:
                    self.pq[ix] = (self.dist_to[w], w)
                    heapify(self.pq)
                    found = True
                    break

            if not found:
                heappush(self.pq, (self.dist_to[w], w))
    
    def has_path_to(self, v: int) -> bool:
        return self.dist_to[v] < float('inf')
    
    def distance_to(self, v: int) -> float:
        return self.dist_to[v]
    
    def path_to(self, v: int):
        if not self.has_path_to(v):
            return None
        
        path = []
        current = v
        while current != self.s:
            path.insert(0, current)
            current = self.edge_to[current]
        path.insert(0, self.s)
        return path
    
    def path_iterator(self, v: int):
        path = self.path_to(v)
        if path:
            for node in path:
                yield node
