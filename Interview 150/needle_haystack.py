class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """

        # just loop through and check for first index that matches needle and keep a ptr there until confirm it's the full needle? 
        # like could brute force by finding all instances of needle length? 
        
        # If needle is empty
        if needle == "":
            return 0
        
        n = len(haystack)
        m = len(needle)
        
        # Check every possible starting position
        for i in range(n - m + 1):
            if haystack[i:i + m] == needle:
                return i
        
        return -1