from collections import deque

class SearchPaths:
    def __init__(self, graph, start: int) -> None:
        self.graph = graph
        self.start = start
        self.marked = []
        self.edge_to = []
        
        for i in range(graph.total_nodes):
            self.marked.append(False)
            self.edge_to.append(-1)

    def has_path_to(self, v: int) -> bool:
        return self.marked[v]

    def path_to(self, v: int):
        if not self.has_path_to(v):
            return None
        path = []
        current = v
        while current != self.start:
            path.insert(0, current)
            current = self.edge_to[current]
        path.insert(0, self.start)
        return path
    
    def path_iterator(self, v: int):
        path = self.path_to(v)
        if path:
            for node in path:
                yield node


class DFSPaths(SearchPaths):
    def __init__(self, graph, start: int) -> None:
        super().__init__(graph, start)
        self._dfs(start)

    def _dfs(self, v: int) -> None:
        self.marked[v] = True

        for neighbor in self.graph.adjacency(v):
            if isinstance(neighbor, tuple):
                w = neighbor[0]
            else:
                w = neighbor
            if not self.marked[w]:
                self.edge_to[w] = v
                self._dfs(w)


class BFSPaths(SearchPaths):
    def __init__(self, graph, start: int) -> None:
        super().__init__(graph, start)
        self._bfs(start)

    def _bfs(self, s: int) -> None:
        q = deque([s])
        self.marked[s] = True
        
        while q:
            v = q.popleft()
            for neighbor in self.graph.adjacency(v):
                if isinstance(neighbor, tuple):
                    w = neighbor[0]
                else:
                    w = neighbor
                if not self.marked[w]:
                    self.edge_to[w] = v
                    self.marked[w] = True
                    q.append(w)
