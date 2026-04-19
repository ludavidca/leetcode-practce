class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def is_valid(chars: List[str]) -> bool:
            seen = []

            for char in chars:
                if char != ".":
                    if char not in seen:
                        seen.append(char)
                    else:
                        return False
            
            return True
        
        for row in board:
            if not is_valid(row):
                return False
        
        for col_i in range(9):
            col = [row[col_i] for row in board]
            if not is_valid(col):
                return False
        
        for i in range(3): # rel square horizontal
            for j in range(3): # rel square vertical
                square = []
                for x in range(i*3, i*3+3):
                    for y in range(j*3, j*3+3):
                        square.append(board[x][y])
                if not is_valid(square):
                    return False
        
        return True


