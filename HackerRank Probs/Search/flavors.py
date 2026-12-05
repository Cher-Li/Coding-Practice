#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'whatFlavors' function below.
#
# The function accepts following parameters:
#  1. INTEGER_ARRAY cost
#  2. INTEGER money
#

def whatFlavors(cost, money):
    # Write your code here
    # use 1 based indexing for response btw
    # ok so, want to buy 2 distinct flavors that sum up to money, print smaller id then larger id
    seen = {} # price : idx 
    for idx, price in enumerate(cost, start = 1):
        # if pick the current price, want to match with an ice cream that sum to money, so need money - price
        needed = money - price
        
        if needed in seen:
            first, second = sorted([seen[needed], idx]) # sort b/c print smaller first, also need to enclose in []
            print(f"{first} {second}")
            return # b/c there's always an uniq soln
        
        if price not in seen: 
            seen[price] = idx 

if __name__ == '__main__':
    t = int(input().strip())

    for t_itr in range(t):
        money = int(input().strip())

        n = int(input().strip())

        cost = list(map(int, input().rstrip().split()))

        whatFlavors(cost, money)
