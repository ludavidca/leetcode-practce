class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        #find the maximum and minimum values of the board

        max_x = len(board[0]) -1
        max_y = len(board)- 1


        #recursive Function

        def backtrack(letters: List[str], x:int, y:int, used_letters:list[tuple]):
            cur_pos = (x, y)
            if not letters:
                return True
            if (not 0 <= x <= max_x) or (not 0<= y<= max_y) or (cur_pos in used_letters) or letters[0] != board[y][x]:
                return False
            else:
                
                return any([backtrack(letters[1:], x+1, y, [cur_pos]+used_letters), backtrack(letters[1:], x-1, y,[cur_pos]+used_letters), backtrack(letters[1:], x, y+1, [cur_pos]+used_letters), backtrack(letters[1:], x, y-1, [cur_pos]+used_letters)]) 
        
        res = False
        for x in range(len(board[0])):
            for y in range(len(board)):
                res = backtrack(list(word), x,y, [])
                if res:
                    break 
            if res:
                break

        return res                