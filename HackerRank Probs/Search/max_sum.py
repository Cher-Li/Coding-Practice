#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'maximumSum' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. LONG_INTEGER_ARRAY a
#  2. LONG_INTEGER m
#

from bisect import bisect_right, insort

def maximumSum(a, m):
    # Write your code here
    # *
    # max value of sum of any of subarrays modulo m
    # brute force is calc all subarrays then sum then modulo m, keep track of max
    # but also like, I guess if fulfil m, can just remove that from the sum in general because sum %m would be the same
    max_mod = 0
    prefix = 0 # running prefix sum modulo m: prefix = sum(a[:i+1]) % m
    sorted_prefixes = [] # all prev seen prefix remainders in sorted order

    for x in a:
        # update running prefix sum and wrap around modulo m
        prefix = (prefix + x) % m 
        max_mod = max(max_mod, prefix) # subarray starts at index 0, 

        # smallest prev prefix > current prefix
        idx = bisect_right(sorted_prefixes, prefix) # insertion index right after any existing prefix values
        if idx < len(sorted_prefixes):
            wrap_mod = (prefix - sorted_prefixes[idx] + m) % m
            # sorted_prefixes[idx] is smallest elmt > prefix
            if wrap_mod > max_mod:
                max_mod = wrap_mod
 
        # If prev <= prefix: (prefix - prev) % m = prefix - prev (smaller than prefix, already covered)
        # If prev >  prefix: (prefix - prev) % m = prefix - prev + m
        # to max (prefix - prev + m), want the smallest prev > prefix

        insort(sorted_prefixes, prefix)

    return max_mod

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        a = list(map(int, input().rstrip().split()))

        result = maximumSum(a, m)

        fptr.write(str(result) + '\n')

    fptr.close()
