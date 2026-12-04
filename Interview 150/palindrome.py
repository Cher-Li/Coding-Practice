class Solution(object):
    def isPalindrome(self, s):
        left = 0
        right = len(s) - 1

        while left < right:

            # Move left pointer until alphanumeric
            while left < right and not s[left].isalnum():
                left += 1

            # Move right pointer until alphanumeric
            while left < right and not s[right].isalnum():
                right -= 1

            # Compare lowercase versions
            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True
        
# class Solution(object):
#     def isPalindrome(self, s):
#         """
#         :type s: str
#         :rtype: bool
#         """
        
#         cleaned = ""
        
#         # Keep only alphanumeric characters and convert to lowercase
#         for char in s:
#             if char.isalnum():
#                 cleaned += char.lower()
        
#         # Check if it reads the same forward and backward
#         return cleaned == cleaned[::-1] 