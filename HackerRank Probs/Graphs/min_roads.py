#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minTime' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY roads
#  2. INTEGER_ARRAY machines
#

def minTime(roads, machines):
    # * 
    # sum up min time needed so there are no reds connected
    # uniq path between any pair so graph is a tree -> no two machines can reach one another <-> each connected component contains at most one machine
    # min time = max time of roads kept
    machine_set = set(machines)
    parent = {}
    has_machine = {}

    def find(x):
        if x not in parent:
            parent[x] = x
            has_machine[x] = x in machine_set
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # destruction time descending
    sorted_roads = sorted(roads, key=lambda edge: edge[2], reverse=True)

    destroy_time = 0
    for u, v, t in sorted_roads:
        ru = find(u)
        rv = find(v)
        if ru == rv:
            continue

        if has_machine[ru] and has_machine[rv]:
            destroy_time += t
            # both ru and rv already contain machine, so keeping this road would connect two machines -> destroy
        else: 
            # otherwise just merge
            parent[rv] = ru
            has_machine[ru] = has_machine[ru] or has_machine[rv]

    return destroy_time

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    roads = []

    for _ in range(n - 1):
        roads.append(list(map(int, input().rstrip().split())))

    machines = []

    for _ in range(k):
        machines_item = int(input().strip())
        machines.append(machines_item)

    result = minTime(roads, machines)

    fptr.write(str(result) + '\n')

    fptr.close()
