class Solution(object):
    def twoSum(self, numbers, target):
        # sorted in non decreasing order and a single arr, so first thought is just, two ptrs at either end, if too large, decrement the right, otherwise increment the left

        left, right = 0, len(numbers) - 1
        
        while left < right:
            current_sum = numbers[left] + numbers[right]
            
            if current_sum == target:
                return [left + 1, right + 1] # 1 index so just remember to add 1
            elif current_sum < target:
                left += 1
            else:
                right -= 1