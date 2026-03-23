# Code to check if a directed graph is a DAG using DFS

class Graph:
    def __init__(self, edges, n):
        self.adjList = [[] for _ in range(n)]

        for src, dest in edges:
            self.adjList[src].append(dest)

def DFS(graph, v, discovered, departure, time):

    discovered[v] = True

    for u in graph.adjList[v]:
        if not discovered[u]:
            time = DFS(graph, u, discovered, departure, time)

    departure[v] = time
    return time + 1

def isDAG(graph, n):
    discovered = [False] * n
    departure = [-1] * n

    time = 0

    for i in range(n):
        if not discovered[i]:
            time = DFS(graph, i, discovered, departure, time)

    for u in range(n):
        for v in graph.adjList[u]:
            if departure[u] <= departure[v]:
                return False

    return True

edges = [
        (0, 1), (0, 3), (1, 2), 
        (1, 3), (3, 2), (3, 4), 
        (3, 0), (5, 6), (6, 3)
        ]

n = 7

graph = Graph(edges, n)

if isDAG(graph, n):
        print("The graph is a DAG")
else:
        print("The graph is NOT a DAG")