class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # left vs right ptr problem, shift left ptr if no longer consecutive? 
        # but I suppose that requires sorting, since we're trying to find consecutive elmts scattered about the arr

        num_set = set(nums) # O(1) lookups
        longest = 0

        for num in num_set:
            if num - 1 not in num_set: # only start counting a streak from numbers that have no left neighbor so all sequences walked from start
                current = num
                streak = 1

                while current + 1 in num_set:
                    current += 1
                    streak += 1

                if streak > longest:
                    longest = streak

        return longest