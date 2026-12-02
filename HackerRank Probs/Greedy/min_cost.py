#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the getMinimumCost function below.
def getMinimumCost(k, c):
    # want to buy len(c) flowers total, ig min is just, keep buying smallest to biggest since don't want to multiply price of each flower by the bigger number? 
    # or because each person's flowers individually gets more expensive, want to get the more expensive ones out of the way, so actually reverse sort it => top k priced flowers only 1x multiply, and so on
    c.sort(reverse=True)
    total_cost = 0

    for i, price in enumerate(c):
        multiplier = (i // k) + 1
        total_cost += multiplier * price

    return total_cost
    
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    nk = input().split()

    n = int(nk[0])

    k = int(nk[1])

    c = list(map(int, input().rstrip().split()))

    minimumCost = getMinimumCost(k, c)

    fptr.write(str(minimumCost) + '\n')

    fptr.close()
