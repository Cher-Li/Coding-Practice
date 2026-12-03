#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'reverseShuffleMerge' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

from collections import Counter
def reverseShuffleMerge(s):
    # Write your code here
    # s is a merge (interspersing) of reverse A and shuffle A, find A
    # and for the merging, I'm guessing both could be broken up? 
    # we want to find two sets of char in the same frequency just reversed / shuffled
    
    total_counts = Counter(s)
    need = {ch: cnt // 2 for ch, cnt in total_counts.items()} # target freq per char is just total_count[c] // 2
    rem = dict(total_counts)
    
    # rem = how many copies of c remain in s at / left of cur index
    # need = how many more copies of c still need to place into A

    res = [] 

    # reversed(A) needs to be in s so scan right to left
    for ch in reversed(s):
        if need[ch] > 0: # if already have enough of ch, it must belong to shuffled version of A so just skip to decrementing
            
            # * 
            while res and ch < res[-1] and rem[res[-1]] > need[res[-1]]:
                popped = res.pop() 
                need[popped] += 1 
            
            # updating res and fulfilling another need
            res.append(ch) 
            need[ch] -= 1
        rem[ch] -= 1

    return "".join(res)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = reverseShuffleMerge(s)

    fptr.write(result + '\n')

    fptr.close()