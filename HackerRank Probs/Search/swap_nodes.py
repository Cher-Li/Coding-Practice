#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'swapNodes' function below.
#
# The function is expected to return a 2D_INTEGER_ARRAY.
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY indexes
#  2. INTEGER_ARRAY queries
#

def swapNodes(indexes, queries):
    # Write your code here
    
    n = len(indexes)
    
    # * 1 indexed adj list: children[node] = [left, right]
    # -1 if no child
    children = [[0, 0] for _ in range(n + 1)]
    for i, (left, right) in enumerate(indexes, start=1):
        children[i][0] = left
        children[i][1] = right

    # def inorder(node, depth, k, result):
    #     if node == -1:
    #         return

    #     if depth % k == 0: # swap left and right if multiple of k
    #         children[node][0], children[node][1] = children[node][1], children[node][0]

    #     # left -> node -> right
    #     left, right = children[node]
    #     inorder(left, depth + 1, k, result)
    #     result.append(node)
    #     inorder(right, depth + 1, k, result)

    output = []
    
    # # processing each query independently from root node 1 depth 1
    # for k in queries:
    #     traversal = []
    #     inorder(1, 1, k, traversal)
    #     output.append(traversal)

    # return output
    
    # alt version to try to get past runtime err
    for k in queries:
        traversal = []
        # explicit stack
        stack = [(1, 1, False)]

        while stack:
            node, depth, visited_children = stack.pop()
            if node == -1:
                continue

            if not visited_children:
                if depth % k == 0:
                    children[node][0], children[node][1] = (
                        children[node][1],
                        children[node][0],
                    )

                left, right = children[node]
                # push in reverse order, right -> node -> left
                if right != -1:
                    stack.append((right, depth + 1, False))
                stack.append((node, depth, True))
                if left != -1:
                    stack.append((left, depth + 1, False))
            else:
                traversal.append(node)

        output.append(traversal)

    return output

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    indexes = []

    for _ in range(n):
        indexes.append(list(map(int, input().rstrip().split())))

    queries_count = int(input().strip())

    queries = []

    for _ in range(queries_count):
        queries_item = int(input().strip())
        queries.append(queries_item)

    result = swapNodes(indexes, queries)

    fptr.write('\n'.join([' '.join(map(str, x)) for x in result]))
    fptr.write('\n')

    fptr.close()
