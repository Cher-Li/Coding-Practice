class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        # let's see what patterns there are, corners just shift over to the other edge, and the 3rd row becomes the 3rd col from the right and so on
        # if you take the transpose where rows become cols the ordering just needs to be switched

        n = len(matrix)

        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse() # [1, 4, 7] -> [7, 4, 1] across, so basically just switching column ordering

        # for layer in range(n // 2):
        #     first = layer
        #     last = n - 1 - layer
        #     for i in range(first, last):
        #         offset = i - first
        #         top = matrix[first][i]

        #         # left -> top
        #         matrix[first][i] = matrix[last - offset][first]
        #         # bottom -> left
        #         matrix[last - offset][first] = matrix[last][last - offset]
        #         # right -> bottom
        #         matrix[last][last - offset] = matrix[i][last]
        #         # top -> right
        #         matrix[i][last] = top