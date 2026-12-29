class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # keep a seen set, for each new num in nums, check if target - num is already in seen
        # and need to return indices so maybe a map of num to indices
        seen = {}  # value -> index

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]
                
            seen[num] = i