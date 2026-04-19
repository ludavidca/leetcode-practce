class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        valid_rows = board.copy()
        valid_cols = []
        valid_squares = []
        for i in range(len(board[0])):
            temp_col = []
            for j in range(9):
                temp_col.append(board[j][i])
            valid_cols.append(temp_col)
        
        for row in range(0, 7, 3):
            for col in range(0, 7, 3):
                square = []
                for r in range(row, row+3):
                    for c in range(col, col+3):
                        square.append(board[r][c])
                valid_squares.append(square)

        print(valid_cols)

        def check_sudoku(array):
            seen = []
            for i in array:
                if i != ".":
                    if not i in seen:
                        seen.append(i)
                    else:
                        return False
            return True
        
        for to_check in valid_rows + valid_cols + valid_squares:
            if not check_sudoku(to_check):
                return False
        
        return True
        
                
            
