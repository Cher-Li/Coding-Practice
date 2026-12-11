#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the maxSubsetSum function below.
def maxSubsetSum(arr):
    # non adjacent elmts with max sum
    # if all are neg, max sum of 0 b/c empty subset
    # could brute force by considering every subset, but DP vibes of shrinking down problem
    # like, starting from first, could either take it in the sum and get max sum of arr skipping the next elmt, or skip it
    # edge cases where individual sums is just arr[i] 
    
    if not arr:
        return 0

    prev2 = 0 # max sum up to i - 2
    prev1 = max(0, arr[0]) # max sum up to i - 1

    for i in range(1, len(arr)):
        # including arr[i] (add to best result up to i - 2) vs excluding arr[i] (up to i - 1)
        current = max(prev1, arr[i] + max(0, prev2)) 
        # if best sum up to i - 2 is negative, best to just skip all and stay 0
        prev2 = prev1
        prev1 = current

    return prev1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input())

    arr = list(map(int, input().rstrip().split()))

    res = maxSubsetSum(arr)

    fptr.write(str(res) + '\n')

    fptr.close()
