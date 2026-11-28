#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'commonChild' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING s1
#  2. STRING s2
#

def commonChild(s1, s2):
    # Write your code here
    # child = can be formed by deleting 0 or more characters, needs to be same order still -> find longest string to be child of both
    # maybe left and right pointer on both sides and test out combinations to narrow down what a child could be? or expanding outwards to incrementally increase length of child? 
    # overlapping subprobs, need some sort of dp where you save the results? 
    
    # dp[i][j] being the longest child between s1 up to i and s2 up to j? 
    # base cases are 0, if s1[i - 1] == s2[j - 1] can increment children length? Otherwise take the max of dropping char from s1 or s2? 
    
    dp = [[0] * (len(s2) + 1) for _ in range(len(s1) + 1)] # *
    
    for i in range(len(s1)):
        dp[i][0] = 0
    for j in range(len(s2)):
        dp[0][j] = 0
    
    for i in range(1, len(s1) + 1):
        for j in range(1, len(s2) + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[len(s1)][len(s2)]
    
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s1 = input()

    s2 = input()

    result = commonChild(s1, s2)

    fptr.write(str(result) + '\n')

    fptr.close()
