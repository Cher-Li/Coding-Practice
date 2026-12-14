class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        # find starting indices all substrings - brute force is just make all the possible substrings and check if in s, but possibly loop through s and check if substring along the way? 

        if not s or not words:
            return []

        word_len = len(words[0]) # all words the same length
        word_count = len(words)
        total_len = word_len * word_count # substr needs to be this length

        from collections import Counter

        target = Counter(words)
        result = []

        # each i as possibly starting offset
        for i in range(word_len):
            left = i
            curr_count = Counter()
            count = 0

            # window in steps of word_len
            for right in range(i, len(s) - word_len + 1, word_len):
                word = s[right:right + word_len]

                if word in target:
                    curr_count[word] += 1
                    count += 1

                    # word appears too many times, shrink window
                    while curr_count[word] > target[word]:
                        left_word = s[left:left + word_len]
                        curr_count[left_word] -= 1
                        count -= 1
                        left += word_len

                    # found a substring
                    if count == word_count:
                        result.append(left)

                        # shift left onwards
                        left_word = s[left:left + word_len]
                        curr_count[left_word] -= 1
                        count -= 1
                        left += word_len
                else:
                    # reset
                    curr_count.clear()
                    count = 0
                    left = right + word_len

        return result