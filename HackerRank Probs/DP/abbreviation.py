#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'abbreviation' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING a
#  2. STRING b
#

def abbreviation(a, b):
    # Write your code here
    # letters can only be capitalized or discarded
    # so if letter in b not in a, automatically NO
    # and check freq, there needs to be more letters in a than b b/c delete from a? any capital letters in a must stay and match b
    # DP prob so, maybe match b based on substrings of a? 
    
    # * dp[i][j] = if first i characters of a (a[:i]) can be converted into first j characters of b (b[:j])
    # base cases of first single char matching? 
    n, m = len(a), len(b)
    dp = [[False] * (m + 1) for _ in range(n + 1)]
    # dp[0][j] = False for j > 0 b/c can't build from nothing
    
    dp[0][0] = True # empty matches empty

    for i in range(1, n + 1):
        if a[i - 1].islower():
            dp[i][0] = dp[i - 1][0]
            # only True if only lowercase letters b/c can delete all of them
        else:
            break

    for i in range(1, n + 1):
        ch = a[i - 1]
        for j in range(1, m + 1):
            target = b[j - 1]
            if ch.isupper(): # can't be deleted, so need to match ch and target
                if ch == target:
                    dp[i][j] = dp[i - 1][j - 1]
            else:
                # 1. delete ch -> dp[i - 1][j] 2. capitalize to match target -> dp[i - 1][j - 1]
                delete_opt = dp[i - 1][j]
                cap_opt = dp[i - 1][j - 1] if ch.upper() == target else False
                dp[i][j] = delete_opt or cap_opt

    return "YES" if dp[n][m] else "NO"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        a = input()

        b = input()

        result = abbreviation(a, b)

        fptr.write(result + '\n')

    fptr.close()
