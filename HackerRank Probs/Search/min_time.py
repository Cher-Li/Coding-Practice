#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the minTime function below.
def minTime(machines, goal):
    # possibly dp problem? I know the machines are independent so just need to sum up amount of items every machine has made at a particular time? 
    # or just directly, for machine in machine, tot_items += day / machine? 
    low = 1
    high = min(machines) * goal # limit of only using one machine
    ans = high

    while low <= high:
        mid = (low + high) // 2 # * 
        total_items = sum(mid // m for m in machines)

        if total_items >= goal: # reached goal, can set ans
            ans = mid
            high = mid - 1
        else:
            low = mid + 1

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    nGoal = input().split()

    n = int(nGoal[0])

    goal = int(nGoal[1])

    machines = list(map(int, input().rstrip().split()))

    ans = minTime(machines, goal)

    fptr.write(str(ans) + '\n')

    fptr.close()
