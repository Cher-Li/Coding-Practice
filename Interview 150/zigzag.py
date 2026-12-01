class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """

        # ok so numRows = 3, it's like, 3, 1 in the middle, 3, and so on (skip 1 between 3s)
        # and for numRows = 4, it's 4, 1 in the 3rd row, 1 in 2rd, then the full 4 (skips 2 between 4d)
        
        # Edge case
        if numRows == 1 or numRows >= len(s):
            return s
        
        # Create rows
        rows = [""] * numRows
        
        current_row = 0
        direction = -1  # controls moving up/down
        
        for char in s:
            rows[current_row] += char # just quite literally build each row
            
            # Change direction at top or bottom
            if current_row == 0 or current_row == numRows - 1:
                direction *= -1
            
            current_row += direction
        
        return "".join(rows) # * 