class Solution(object):
    def gameOfLife(self, board):
        """
        :type board: List[List[int]]
        :rtype: None Do not return anything, modify board in-place instead.
        """
        # just loop through all cells and check the neighbors? 
        
        rows, cols = len(board), len(board[0])

        # Directions for the 8 neighbors
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),          (0, 1),
            (1, -1),  (1, 0), (1, 1)
        ]

        for r in range(rows):
            for c in range(cols):
                
                live_neighbors = 0

                # Count live neighbors
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols: # also checks bounds
                        # abs() handles transitional states
                        if abs(board[nr][nc]) == 1:
                            live_neighbors += 1

                # Rule 1 or 3: live cell dies
                if board[r][c] == 1 and (live_neighbors < 2 or live_neighbors > 3):
                    board[r][c] = -1   # live -> dead

                # Rule 4: dead cell becomes live
                if board[r][c] == 0 and live_neighbors == 3:
                    board[r][c] = 2    # dead -> live
                    # 2 b/c want to track original live neighbors as 1

        # Finalize the board
        for r in range(rows):
            for c in range(cols):
                if board[r][c] > 0:
                    board[r][c] = 1
                else:
                    board[r][c] = 0