#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'balancedForest' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY c
#  2. 2D_INTEGER_ARRAY edges
#

# *** 
# post order traversal 
def _compute_subtree_sums(c, adj, root=1):
    n = len(c)
    parent = [0] * (n + 1)
    parent[root] = -1
    order = []
    stack = [root]

    # pre-order first so reversing order gives bottom-up processing
    while stack:
        node = stack.pop()
        order.append(node)
        for nxt in adj[node]:
            if nxt != parent[node]:
                parent[nxt] = node
                stack.append(nxt)

    # accumulate each node's value plus all child subtree sums
    sub = [0] * (n + 1)
    for node in reversed(order):
        total_sub = c[node - 1]
        for nxt in adj[node]:
            if nxt != parent[node]:
                total_sub += sub[nxt]
        sub[node] = total_sub

    return sub, parent

# 2 components equal target, third <= target, want to add target - third, 0 if already balanced
def _record_best(target, third, best):
    if 0 <= third <= target:
        diff = target - third
        if 0 <= diff < best: # not just < diff
            return diff
    return best


def _best_for_node(s, total, anc_counts, exited_counts, best):
    # remaining sum if two components have sum s
    rem = total - 2 * s

    # Disjoint subtrees
    # sum rem: s, rem, and s (third = rem)
    if exited_counts.get(rem, 0) > 0:
        best = _record_best(s, rem, best)
    
    # sum s: s, s, and rem (third = rem)
    if exited_counts.get(s, 0) > 0:
        best = _record_best(s, rem, best)
        
    # total - s is even, disjoint subtree of sum half splits the rest into two half pieces and one s piece (third = s) 
    if (total - s) % 2 == 0:
        half = (total - s) // 2
        if exited_counts.get(half, 0) > 0:
            best = _record_best(half, s, best)

    # Strict ancestors currently on the root-to-node path
    # cutting node (sum s) and an ancestor (sum a > s) yields: s, a - s, and total - a
    
    # a = 2 * s -> s, s, and rem (third = rem)
    if anc_counts.get(2 * s, 0) > 0:
        best = _record_best(s, rem, best)
    
    # a = total - s -> s, rem, and s (third = rem)
    if anc_counts.get(total - s, 0) > 0:
        best = _record_best(s, rem, best)
    
    # a = (total + s) // 2 -> two pieces of (total - s) // 2 and one of s (third = s)
    if (total + s) % 2 == 0:
        anc_target = (total + s) // 2
        if anc_counts.get(anc_target, 0) > 0:
            best = _record_best((total - s) // 2, s, best)

    return best

def balancedForest(c, edges):
    n = len(c)
    if n < 3:
        # at least 3 nodes to split into 3 non-empty components
        return -1

    # 1 indexed undirected adjacency list
    total = sum(c)
    adj = [[] for _ in range(n + 1)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    # anc_counts: subtree sums of strict ancestors on DFS path
    # exited_counts: subtree sums of subtrees processed before node
    sub, parent = _compute_subtree_sums(c, adj, root=1)
    anc_counts = {}
    exited_counts = {}
    ans = float("inf")

    # iterative dfs
    # (node, exiting) markers to maintain exact path & exit sets
    dfs_stack = [(1, False)]
    while dfs_stack:
        node, exiting = dfs_stack.pop()
        val = sub[node]
        
        # leave node: remove it from active ancestors and record it as exited
        if exiting:
            anc_counts[val] -= 1
            if anc_counts[val] == 0:
                del anc_counts[val]
            if node != 1:
                exited_counts[val] = exited_counts.get(val, 0) + 1
            continue

        # eval cuts above node
        if node != 1 and val < total:
            ans = _best_for_node(val, total, anc_counts, exited_counts, ans)

        # enter node: push exit marker first then children
        anc_counts[val] = anc_counts.get(val, 0) + 1
        dfs_stack.append((node, True))
        for nxt in adj[node]:
            if nxt != parent[node]:
                dfs_stack.append((nxt, False))

    return -1 if ans == float("inf") else ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        n = int(input().strip())

        c = list(map(int, input().rstrip().split()))

        edges = []

        for _ in range(n - 1):
            edges.append(list(map(int, input().rstrip().split())))

        result = balancedForest(c, edges)

        fptr.write(str(result) + '\n')

    fptr.close()
