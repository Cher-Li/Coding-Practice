#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'maxRegion' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY grid as parameter.
#

def maxRegion(grid):
    # DFS, searching for the max / "deepest" region per cell
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    visited = set()

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1),
    ]

    def dfs(r, c):
        visited.add((r, c))
        size = 1

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            # check conditions for connected to a 1 cell
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] == 1
                and (nr, nc) not in visited
            ):
                size += dfs(nr, nc)

        return size

    largest_region = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in visited:
                largest_region = max(largest_region, dfs(r, c))

    return largest_region
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    m = int(input().strip())

    grid = []

    for _ in range(n):
        grid.append(list(map(int, input().rstrip().split())))

    res = maxRegion(grid)

    fptr.write(str(res) + '\n')

    fptr.close()
