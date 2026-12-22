#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'roadsAndLibraries' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER c_lib
#  3. INTEGER c_road
#  4. 2D_INTEGER_ARRAY cities
#

from collections import defaultdict, deque
def roadsAndLibraries(n, c_lib, c_road, cities):
    # Write your code here
    # * O(N + M), M = len(cities)
    # if in connected component, as long as 1 has library they all can reach
    if c_lib <= c_road or not cities:
        return n * c_lib
        # c_lib <= c_road: Building a library in every city costs n * c_lib, which is cheaper than (or equal to) connecting cities with roads

    # For each connected component of size k, build 1 library and k - 1 roads so all k cities are connected to that library
    adj = defaultdict(list)
    for u, v in cities:
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * (n + 1)
    total_cost = 0

    for start in range(1, n + 1):
        if visited[start]:
            continue

        # Explore one connected component
        visited[start] = True
        queue = deque([start])
        component_size = 0

        while queue:
            curr = queue.popleft()
            component_size += 1
            for nxt in adj[curr]:
                if not visited[nxt]:
                    visited[nxt] = True
                    queue.append(nxt)

        # sum across all C connected components
        total_cost += c_lib + (component_size - 1) * c_road

    return total_cost

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        c_lib = int(first_multiple_input[2])

        c_road = int(first_multiple_input[3])

        cities = []

        for _ in range(m):
            cities.append(list(map(int, input().rstrip().split())))

        result = roadsAndLibraries(n, c_lib, c_road, cities)

        fptr.write(str(result) + '\n')

    fptr.close()
