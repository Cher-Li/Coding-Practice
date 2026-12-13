#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'candies' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER_ARRAY arr
#

def candies(n, arr):
    # Write your code here
    # oh I've seen the leetcode prob for this
    # you sweep left to right, double check the right child has one more candy than the left if higher rating, then vice versa right to left
    # candies = [] # all init to 1 instead
    candies = [1] * len(arr)
    for i in range(1, len(arr)): # * start w/ 1 and check i - 1
        # left to right sweep
        if arr[i] > arr[i - 1]:
            candies[i] = candies[i - 1] + 1
    for j in range(len(arr) - 2, -1, -1): # * len(arr) - 2
        # right to left sweep
        if arr[j] > arr[j + 1]:
            # candies[i] = candies[i + 1] + 1
            candies[j] = max(candies[j], candies[j + 1] + 1) # keep larger value if already fit criteria
    
    return sum(candies)
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr_item = int(input().strip())
        arr.append(arr_item)

    result = candies(n, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
