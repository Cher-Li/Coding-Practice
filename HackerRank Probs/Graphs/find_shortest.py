#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the findShortest function below.

#
# For the weighted graph, <name>:
#
# 1. The number of nodes is <name>_nodes.
# 2. The number of edges is <name>_edges.
# 3. An edge exists between <name>_from[i] to <name>_to[i].
#
#

from collections import deque

# * BFS to find shortest, use multi src BFS instead
def findShortest(graph_nodes, graph_from, graph_to, ids, val):
    # solve here
    adj = [[] for _ in range(graph_nodes + 1)]
    for u, v in zip(graph_from, graph_to):
        adj[u].append(v)
        adj[v].append(u)
        
    # queue w/ every node s, ids[s - 1] == val
    dist = [-1] * (graph_nodes + 1)
    origin = [-1] * (graph_nodes + 1)
    queue = deque()
    for node in range(1, graph_nodes + 1):
        if ids[node - 1] == val:
            dist[node] = 0
            origin[node] = node
            queue.append(node)

    # at least two nodes of color val to form a pair
    if len(queue) < 2:
        return -1

    best = float("inf")

    while queue:
        # pop u and check each neighbor v
        u = queue.popleft()

        # future pair can only have distance >= dist[u] + dist[u]
        if dist[u] * 2 >= best:
            break

        for v in adj[u]:
            if origin[v] == -1: # if not visited
                dist[v] = dist[u] + 1
                origin[v] = origin[u]
                queue.append(v)
            elif origin[v] != origin[u]: # already reached from a different starting node
                candidate = dist[u] + 1 + dist[v] # valid path connecting two distinct nodes of color val
                
                # update shortest path
                if candidate < best:
                    best = candidate

    return -1 if best == float("inf") else best

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    graph_nodes, graph_edges = map(int, input().split())

    graph_from = [0] * graph_edges
    graph_to = [0] * graph_edges

    for i in range(graph_edges):
        graph_from[i], graph_to[i] = map(int, input().split())

    ids = list(map(int, input().rstrip().split()))

    val = int(input())

    ans = findShortest(graph_nodes, graph_from, graph_to, ids, val)

    fptr.write(str(ans) + '\n')

    fptr.close()
