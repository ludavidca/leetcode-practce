class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def containsduplicate(input: List[str]) -> bool:
            temp_array = []
            for i in input:
                if i not in temp_array:
                    if i != ".":
                        temp_array.append(i)
                else:
                    return True
            return False
        
        boardrows = board.copy()
        boardcols = []

        for i in range(9):
            col = []
            for j in range(9):
                col.append(board[j][i])
            board.append(col)
        
        squares = []
        for h in range(3):
            for i in range(3):
                square = []
                for j in range(3):
                    for k in range(3):
                        square.append(board[j+3*h][k+3*i])
                board.append(square)
        
        for i in board:
            if containsduplicate(i):
                return False
        
        return True
            