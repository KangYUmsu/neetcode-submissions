class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen_row = [set() for _ in range(9)]
        seen_column = [set() for _ in range(9)]
        seen_subblock = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                block_num = (i // 3) * 3 + j // 3
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen_row[i] or  board[i][j] in seen_column[j] or board[i][j] in seen_subblock[block_num]:
                    return False
                else:
                    seen_row[i].add(board[i][j])
                    seen_column[j].add(board[i][j])
                    seen_subblock[block_num].add(board[i][j])
                    
        
        return True