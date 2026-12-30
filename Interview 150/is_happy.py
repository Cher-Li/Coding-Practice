class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        
        # keep reiterating this process
        def get_next(num):
            total = 0
            while num > 0:
                digit = num % 10
                total += digit * digit # keep summing square of digits
                num //= 10
            return total
        
        seen = set() # to check if loop in cycle
        
        while n != 1 and n not in seen:
            seen.add(n)
            n = get_next(n)
        
        return n == 1 # if ends in 1, happy, otherwise false