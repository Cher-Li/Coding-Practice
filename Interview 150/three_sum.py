class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        # unique elmts within triplet and sum to 0
        # brute force is just, check all triplets, put in set as sorted triplet to remove duplicates
        # break down into smaller prob, if pick a pair of elmts, the last one needs to be negative of sum <- not sure if time complexity too much tho
        # binary search of sorts? 
        # oh yea, if fix the middle one to be 0, just check left and right when sorted, like -2 + 0 + 2 and -1 + 0 + 1? 

        nums.sort()
        n = len(nums)
        ans = []

        # O(N), nums[i] is the smallest and so just check next elmt and last elmt
        for i in range(n - 2):
            if nums[i] > 0: # can't sum to 0 if already > 0
                break

            if i and nums[i] == nums[i - 1]:
                continue # skips duplicates
            
            j, k = i + 1, n - 1

            while j < k:
                x = nums[i] + nums[j] + nums[k]

                if x < 0: # too negative
                    j += 1
                elif x > 0: # too positive
                    k -= 1
                else: # is a triplet, increment / decrement for next triplet
                    ans.append([nums[i], nums[j], nums[k]])
                    j, k = j + 1, k - 1

                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return ans