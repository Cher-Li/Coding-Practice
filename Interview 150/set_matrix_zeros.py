class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        
        # keep track of all 0 elmts and set the row / col to 0 
        if not matrix or not matrix[0]:
            return

        rows, cols = len(matrix), len(matrix[0])
        zero_rows = set()
        zero_cols = set()

        # record all rows and columns w/ zero
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)

        # zero out flagged rows and columns
        for r in range(rows):
            for c in range(cols):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0