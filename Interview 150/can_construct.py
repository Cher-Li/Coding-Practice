class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        counts = {}

        # Count letters in magazine
        for ch in magazine:
            counts[ch] = counts.get(ch, 0) + 1

        # Use letters for ransomNote
        for ch in ransomNote:
            if counts.get(ch, 0) == 0:
                return False
            counts[ch] -= 1

        return True