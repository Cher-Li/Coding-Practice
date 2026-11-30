#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'luckBalance' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER k
#  2. 2D_INTEGER_ARRAY contests
#

def luckBalance(k, contests):
    # Write your code here
    # init 0, if win -L[i], otherwise +L[i], if lose no more than k important contests (T[i] = 1) what's max luck after
    # so if lose no more than k important contests, needs to win tot_important - k contests, win the lowest value <- sort by L[i] and pick the first few where T[i] is 1
    # and if T[i] = 0 always add to final luck value, can always lose
    
    luck = 0
    important = [] 

    for l_val, t_val in contests:
        if t_val == 0:
            luck += l_val # always add to final
        else:
            important.append(l_val) # deal w/ the important contests

    important.sort()

    # can lose up to k highest luck important contests and win the rest
    losses_allowed = min(k, len(important))
    win_count = len(important) - losses_allowed

    # * subtract luck from winning, add luck from losing
    luck -= sum(important[:win_count])
    luck += sum(important[win_count:])

    return luck

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    contests = []

    for _ in range(n):
        contests.append(list(map(int, input().rstrip().split())))

    result = luckBalance(k, contests)

    fptr.write(str(result) + '\n')

    fptr.close()
