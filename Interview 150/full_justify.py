class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """

        # greedy so, loop through words and see how many can fit in the width, pad afterwards
        
        res = []
        i = 0
        
        while i < len(words):
            line_words = [] # words on cur line
            line_len = 0 # char lengths of line_words
            
            # line_len is existing letters, len(line_words) is the min spacing between each word and words[i], len(words[i]) is candidate word
            while i < len(words) and line_len + len(line_words) + len(words[i]) <= maxWidth:
                line_words.append(words[i])
                line_len += len(words[i])
                i += 1
            
            # Last line or single word -> left justified
            if i == len(words) or len(line_words) == 1:
                line = " ".join(line_words)
                line += " " * (maxWidth - len(line)) # only add space on end
            
            # middle line, full justify
            else:
                total_spaces = maxWidth - line_len
                gaps = len(line_words) - 1 # spaces between words
                
                even_spaces = total_spaces // gaps
                extra_spaces = total_spaces % gaps
                
                line = ""
                
                # attaching each word except last alongside calculated gap spaces
                for j in range(gaps):
                    line += line_words[j]
                    
                    # Left gaps get extra spaces first
                    spaces = even_spaces
                    if j < extra_spaces:
                        spaces += 1
                        
                    line += " " * spaces
                
                line += line_words[-1] # no trailing spaces after
            
            res.append(line)
        
        return res