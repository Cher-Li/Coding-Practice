from collections import Counter

class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        m = len(s)
        n = len(t) 

        # return min wind substr of s s.t. every char in t included (keep freq of char), "" otherwise
        if n > m:
            return "" 
        # maybe 2 ptrs, shift inwards if encounter char not in t? 
        # probably need Counter() of each substr window? 
        # or like, starting at each letter, expand to the right until all char of t covered, then just keep the min length? 
        # the hint says to expand left ptr when reach right ptr limit to see if smaller window that still keeps all char
        need = Counter(t)
        required = len(need) # num distinct char to match
        window = {}
        formed = 0 # how many unique char in t meet the required count

        best_len = float("inf")
        best_range = (0, 0)

        left = 0
        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]: # one more uniq char satisfied
                formed += 1

            # shrink from left, window should cover all of t
            while left <= right and formed == required: # only 1 running window ct and track if t satisfied
                cur_len = right - left + 1

                # record only if better aka smaller window
                if cur_len < best_len:
                    best_len = cur_len
                    best_range = (left, right)

                left_ch = s[left]
                window[left_ch] -= 1 # keep shrinking window

                # if drops count below what t requires, exit b/c invalid window
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                
                left += 1

        if best_len == float("inf"):
            return ""

        l, r = best_range
        return s[l : r + 1]