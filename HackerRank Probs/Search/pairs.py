#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'pairs' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY arr
#

def pairs(k, arr):
    # Write your code here
    # num of pairs of arr elmts with difference equal to target value
    # brute force is just check every pairing and subtract to check
    # num[i] - num[j] = k <- also take into account it's always the larger num - smaller for a positive k
    # so maybe sort then use left and right ptr, and each int unique so if there's a match there's only one other +1 to the counter
    
    arr.sort()
    left = 0
    right = 1
    count = 0
    n = len(arr)

    while right < n:
        diff = arr[right] - arr[left]
        if diff == k:
            count += 1
            left += 1
            right += 1
        elif diff < k:
            right += 1
        else:
            left += 1
            if left == right:
                right += 1

    return count
    
    # O(N): 
    # num_set = set(arr)
    # count = 0
    # for x in num_set:
    #     if x + k in num_set:
    #         count += 1
    # return count

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    result = pairs(k, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
