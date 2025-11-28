#Implementing Prim's Algorithm in Python
import heapq

def prims_algorithm(graph, start):
    """
    Prim’s Algorithm to find Minimum Spanning Tree (MST)
    graph: adjacency list → {node: [(neighbor, weight), ...]}
    start: starting vertex
    """
    visited = set()               # keeps track of visited nodes
    min_heap = [(0, start)]       # (weight, node)
    mst_cost = 0
    mst_edges = []

    while min_heap:
        weight, u = heapq.heappop(min_heap)   # pick smallest edge
        if u in visited:
            continue

        visited.add(u)
        mst_cost += weight

        if weight != 0:
            mst_edges.append((u, weight))

        for v, w in graph[u]:                 # for all neighbors
            if v not in visited:
                heapq.heappush(min_heap, (w, v))

    return mst_cost, mst_edges


# Example graph (Adjacency List)
graph = {
    'A': [('B', 2), ('C', 3)],
    'B': [('A', 2), ('C', 1), ('D', 1)],
    'C': [('A', 3), ('B', 1), ('D', 4)],
    'D': [('B', 1), ('C', 4)]
}

cost, edges = prims_algorithm(graph, 'A')
print("Total Cost of MST:", cost)
print("Edges in MST:", edges)
