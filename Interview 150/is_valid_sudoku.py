class Solution(object):
    def isValidSudoku(self, board):
        # 1. check row / col having unique digits
        # 2. maybe convert position to sub box number

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == ".":
                    continue

                # * 0 to 9 box index
                box_index = (r // 3) * 3 + (c // 3)

                # checking for duplicates
                if (val in rows[r] or
                    val in cols[c] or
                    val in boxes[box_index]):
                    return False

                rows[r].add(val)
                cols[c].add(val)
                boxes[box_index].add(val)

        return True