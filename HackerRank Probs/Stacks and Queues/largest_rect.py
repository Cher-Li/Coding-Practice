#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'largestRectangle' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts INTEGER_ARRAY h as parameter.
#

def largestRectangle(h):
    # join k adj buildings, area of k * min(h[i], h[i+1]...)
    # brute force is looping through all k from 0 to len(h) and keep track of max across each window of that length
    # * O(N) 
    
    stack = []  # indices of bars with increasing heights
    max_area = 0
    n = len(h)

    # iterate bar index i from 0 to n - 1
    for i in range(n + 1):
        curr_height = h[i] if i < n else 0

        # if height at stack[-1] is >= to the current height
        while stack and h[stack[-1]] >= curr_height:
            height = h[stack.pop()] # popped bar is the min height for rect (limit)
            left_bound = stack[-1] if stack else -1
            width = i - left_bound - 1 # width i if stack empty, otherwise first shorter bar to left is at stack[-1]
            # also right boundary of i = first bar to the right that is shorter
            
            area = height * width
            if area > max_area:
                max_area = area # keep updating to return later

        stack.append(i)

    return max_area

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    h = list(map(int, input().rstrip().split()))

    result = largestRectangle(h)

    fptr.write(str(result) + '\n')

    fptr.close()
