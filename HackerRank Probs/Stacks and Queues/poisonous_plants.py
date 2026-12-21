#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'poisonousPlants' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY p as parameter.
#

def poisonousPlants(p):
    # Write your code here
    # brute force is to loop through to compare plants w/ its left, remove if value is greater, but probably not efficient
    # so in the end it's, we need to find a state where everything is in descending order, no higher than the one on the left? 
    # * track when each plant dies using a stack of (pesticide, days_to_die) pairs, O(N) 
    
    stack = []
    max_days_overall = 0

    # leftmost plant (p[0]) never has a plant to its left, never dies (days = 0) -> (p[0], 0) onto the stack
    # for subsequent vals: 
    for val in p:
        days_needed = 0
        # pop plants with pesticide >= current plant
        while stack and stack[-1][0] >= val:
            _, top_days = stack.pop()
            days_needed = max(days_needed, top_days)

        if stack:
            # plant w/ less pesticide exists to left, 'val' dies a day after blocking elmts between them finish dying
            days_needed += 1
            # stack[-1][0] < val, so val will eventually be killed by stack[-1]
        else:
            # no plant to the left less pesticide so 'val' never dies
            days_needed = 0

        max_days_overall = max(max_days_overall, days_needed)
        stack.append((val, days_needed))

    return max_days_overall

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    p = list(map(int, input().rstrip().split()))

    result = poisonousPlants(p)

    fptr.write(str(result) + '\n')

    fptr.close()
