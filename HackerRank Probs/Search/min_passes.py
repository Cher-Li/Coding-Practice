#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimumPasses' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. LONG_INTEGER m
#  2. LONG_INTEGER w
#  3. LONG_INTEGER p
#  4. LONG_INTEGER n
#

def minimumPasses(m, w, p, n):
    # Write your code here
    # * 
    # each pass is m x w, can increment m and w by subtracting p
    # want to balance saving money to contribute to final candies vs using that money to buy machines / hire workers? 
    
    passes = 0
    candies = 0
    min_passes = math.ceil(n / (m * w))

    while passes < min_passes:
        # * can't buy upgrades so fast forward
        if candies < p:
            needed = p - candies
            prod = m * w
            jump = (needed + prod - 1) // prod  # ceil(needed / prod)

            # don't jump past cur best known answer
            if passes + jump >= min_passes:
                return min_passes

            passes += jump
            candies += jump * prod

            if candies >= n:
                return min(min_passes, passes)

        # buy as many as machines / hire workers as possible
        buy = candies // p
        candies -= buy * p

        # yea balance the two to max m * w instead of only incrementing one
        total = m + w + buy
        half = total // 2
        # add upgrades to the smaller of the two or split even
        if m > w:
            m = max(m, half)
            w = total - m
        else:
            w = max(w, half)
            m = total - w

        # one pass w/ updated m and w
        passes += 1
        candies += m * w

        if candies >= n:
            return min(min_passes, passes)

        # stop buying and just get to n
        rem_passes = (n - candies + (m * w) - 1) // (m * w)
        min_passes = min(min_passes, passes + rem_passes)

    return min_passes
    # there's also a binary search version? 

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    m = int(first_multiple_input[0])

    w = int(first_multiple_input[1])

    p = int(first_multiple_input[2])

    n = int(first_multiple_input[3])

    result = minimumPasses(m, w, p, n)

    fptr.write(str(result) + '\n')

    fptr.close()
