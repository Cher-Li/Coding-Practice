#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimumMoves' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING_ARRAY grid
#  2. INTEGER startX
#  3. INTEGER startY
#  4. INTEGER goalX
#  5. INTEGER goalY
#

from collections import deque
def minimumMoves(grid, startX, startY, goalX, goalY):
    # Write your code here
    # possibly a queue problem? I mean we're just trying to match startX with goalX and startY with goalY? want to move it to the closest row / col edge? no can move along any row / col and it counts as one move, just deal w/ X's as detours
    # * 
    
    n = len(grid)
    if (startX, startY) == (goalX, goalY):
        return 0

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    visited = [[False] * n for _ in range(n)]
    visited[startX][startY] = True

    queue = deque([(startX, startY, 0)])

    while queue:
        x, y, dist = queue.popleft()

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            # slide along until boundary or X
            while 0 <= nx < n and 0 <= ny < n and grid[nx][ny] != 'X':
                if not visited[nx][ny]:
                    if (nx, ny) == (goalX, goalY):
                        return dist + 1
                    visited[nx][ny] = True
                    queue.append((nx, ny, dist + 1))

                nx += dx
                ny += dy

    return -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    grid = []

    for _ in range(n):
        grid_item = input()
        grid.append(grid_item)

    first_multiple_input = input().rstrip().split()

    startX = int(first_multiple_input[0])

    startY = int(first_multiple_input[1])

    goalX = int(first_multiple_input[2])

    goalY = int(first_multiple_input[3])

    result = minimumMoves(grid, startX, startY, goalX, goalY)

    fptr.write(str(result) + '\n')

    fptr.close()
