#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the triplets function below.
def triplets(a, b, c):
    # not actually increasing values, we want the middle q to be >= both p and r
    # so I guess main focus is on b, keep a running ptr and that should be the limit for both a and c, so increment until a and c are <= the value in b and just find all triplets
    # also distinct triplets so make them sets first
    
    a_sorted = sorted(set(a))
    b_sorted = sorted(set(b))
    c_sorted = sorted(set(c))
    ptr_a = 0 # count of elements in a <= q
    ptr_c = 0 # count of elements in c <= q
    total = 0

    for q in b_sorted:
        while ptr_a < len(a_sorted) and a_sorted[ptr_a] <= q:
            ptr_a += 1

        while ptr_c < len(c_sorted) and c_sorted[ptr_c] <= q:
            ptr_c += 1

        # * 
        total += ptr_a * ptr_c # and get the amount of distinct triplets per q in b

    return total

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    lenaLenbLenc = input().split()

    lena = int(lenaLenbLenc[0])

    lenb = int(lenaLenbLenc[1])

    lenc = int(lenaLenbLenc[2])

    arra = list(map(int, input().rstrip().split()))

    arrb = list(map(int, input().rstrip().split()))

    arrc = list(map(int, input().rstrip().split()))

    ans = triplets(arra, arrb, arrc)

    fptr.write(str(ans) + '\n')

    fptr.close()
