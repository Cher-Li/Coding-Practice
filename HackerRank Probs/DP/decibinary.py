#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'decibinaryNumbers' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts LONG_INTEGER x as parameter.
#

# only run once: 
# MAX_V = 300
MAX_D = 20
MAX_V = 300000
# MAX_D = 25

# dp = [[0] * (MAX_V + 1) for _ in range(MAX_D + 1)]
# dp[0][0] = 1 # # 0 digits can only form value 0 (1 empty way)
# # dp[d][v]: number of ways to form decibinary value v using d positions

# for d in range(1, MAX_D + 1):
#     # weight of the newly added (d - 1)-th digit: 2^(d - 1)
#     weight = 1 << (d - 1) 
    
#     for v in range(MAX_V + 1): 
#         total = 0
#         for dig in range(10): # placing all possible digits at d - 1
#             prev_v = v - dig * weight
#             if prev_v < 0:
#                 break # larger digits only make prev_v more negative
#             total += dp[d - 1][prev_v]
#         dp[d][v] = total

# val_count = [0] * (MAX_V + 1) # tot num of valid decibinary numbers evaluating to [v]
# val_count[0] = 1
# for v in range(1, MAX_V + 1):
#     cnt = 0
    
#     # valid num of "length" digits must start w/ non-zero digit
#     # then the rest need to sum to v - lead * 2^(length - 1)
#     for length in range(1, MAX_D + 1):
#         weight = 1 << (length - 1)
#         for lead in range(1, 10):
#             rem = v - lead * weight
#             if rem < 0:
#                 break
#             cnt += dp[length - 1][rem]
#     val_count[v] = cnt

dp = [[0] * (MAX_V + 1) for _ in range(MAX_D + 1)]
dp[0][0] = 1

for d in range(1, MAX_D + 1):
    w = 1 << (d - 1)
    prev, cur = dp[d - 1], dp[d]
    for v in range(MAX_V + 1):
        t = prev[v]
        if v >= w:
            t += cur[v - w]
        if v >= 10 * w:
            t -= prev[v - 10 * w]
        cur[v] = t

val_count = dp[MAX_D]
# skip val_count loop, dp[MAX_D][v] counts each decibinary number once (padded with leading zeros) so val_count[v] = dp[MAX_D][v]

pref = [0] * (MAX_V + 1) # cumulative count of decibinary numbers w/ evaluated value <= v, binary search
pref[0] = val_count[0]
for v in range(1, MAX_V + 1):
    pref[v] = pref[v - 1] + val_count[v]

def decibinaryNumbers(x):
    # Write your code here
    # inf list of non neg decibinary nums, sorted in increasing order of decimal value, if same decimal value, order by interpretating the decibinary as decimal
    # print xth decibinary num on new line
    # brute force would just be build up to xth decibinary num? 
    # like for 4, decibinary would be 4, 12 b/c 1 * 2^1 + 2 * 2^0, need to keep incrementing first num
    # is there a pattern in number of decibinary representations per decimal
    
    if x == 1:
        return 0

    # smallest decimal value target_val st tot count of nums w/ value <= target_val at least x
    lo, hi = 1, MAX_V
    while lo < hi:
        mid = (lo + hi) // 2
        if pref[mid] >= x:
            hi = mid
        else:
            lo = mid + 1

    target_val = lo
    # global 1-based index x -> 1-based position rank
    # group that all eval to target_val
    rank = x - pref[target_val - 1]

    length = 1
    # if same decibinary value, order by decimal value
    while length <= MAX_D:
        weight = 1 << (length - 1)
        ways_for_len = 0
        for lead in range(1, 10):
            rem = target_val - lead * weight
            if rem < 0:
                break
            ways_for_len += dp[length - 1][rem]
        
        # digit len containing the rank-th number for target_val
        if rank <= ways_for_len:
            break
        rank -= ways_for_len # otherwise skip all nums and continue to length + 1
        length += 1

    # reconstruct digits from most significant (index length - 1) down to 0
    digits = []
    cur_val = target_val
    for pos in range(length - 1, -1, -1):
        weight = 1 << pos
        start_dig = 1 if pos == length - 1 else 0
        for dig in range(start_dig, 10):
            rem = cur_val - dig * weight
            if rem < 0:
                continue
                
            # num ways to finish the remaining pos positions (indices 0..pos-1)
            ways = dp[pos][rem]
            if ways >= rank:
                # fits within the remaining rank so keep
                digits.append(str(dig))
                cur_val = rem
                break
            rank -= ways 
            # skip all completions starting with dig and test the next digit

    # combine chosen digits
    return int("".join(digits))


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        x = int(input().strip())

        result = decibinaryNumbers(x)

        fptr.write(str(result) + '\n')

    fptr.close()
