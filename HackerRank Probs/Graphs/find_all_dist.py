# reminds me of dijkstra but all edges same length so BFS earlier nodes are always shorter length -> FIFO queue (collections.deque)
from collections import deque

class Graph:
    def __init__(self, n: int):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def connect(self, u: int, v: int) -> None:
        self.adj[u].append(v)
        self.adj[v].append(u)

    def find_all_distances(self, start: int) -> None:
        # init distances
        distances = [-1] * self.n
        distances[start] = 0

        queue = deque([start])
        while queue:
            curr = queue.popleft()
            # for each neighbor, if previously -1, update
            for neighbor in self.adj[curr]:
                if distances[neighbor] == -1:
                    distances[neighbor] = distances[curr] + 6
                    queue.append(neighbor)

        # print all except current start node
        result = [str(distances[i]) for i in range(self.n) if i != start]
        print(" ".join(result))

t = int(input())
for i in range(t):
    n,m = [int(value) for value in input().split()]
    graph = Graph(n)
    for i in range(m):
        x,y = [int(x) for x in input().split()]
        graph.connect(x-1,y-1) 
    s = int(input())
    graph.find_all_distances(s-1)