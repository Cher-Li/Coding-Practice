#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the riddle function below.
def riddle(arr):
    # complete this function
    # keep a running ans arr, ans[i] is the max value of the window of size i + 1 where you pick the min of each window
    # brute force is looping through each window of size i, keep the min, then calc max, but maybe not efficient
    # * stack prob O(N) 
    
    n = len(arr)
    if n == 0:
        return []

    left = [-1] * n # index of the nearest smaller element to the left of i
    right = [n] * n # nearest smaller element to the right of i
    stack = []
    # arr[i] = min of every contiguous subarray inside (left[i], right[i]) w/ max length span = right[i] - left[i] - 1
    # b/c arr[i] valid window min for length span, also valid for any smaller window length L <= span so arr[i] is a candidate for ans[span - 1]

    # Previous smaller element index for each i
    for i in range(n):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        left[i] = stack[-1] if stack else -1
        stack.append(i)

    stack.clear()

    # Next smaller element index for each i
    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        right[i] = stack[-1] if stack else n
        stack.append(i)

    # ans[k] stores the max of window minimums for window size k + 1
    ans = [0] * n
    for i in range(n):
        length = right[i] - left[i] - 1
        idx = length - 1
        if arr[i] > ans[idx]:
            ans[idx] = arr[i]

    # Propagate larger window results down to smaller windows
    for i in range(n - 2, -1, -1):
        if ans[i + 1] > ans[i]:
            ans[i] = ans[i + 1]
            # larger window's max-of-mins is always at least as large as a smaller window's max-of-mins

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input())

    arr = list(map(int, input().rstrip().split()))

    res = riddle(arr)

    fptr.write(' '.join(map(str, res)))
    fptr.write('\n')

    fptr.close()
