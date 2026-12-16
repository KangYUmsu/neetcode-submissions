class Solution:
    def isValidList(self, sublist: List[str]) -> bool:
        seen = set()
        for str_element in sublist:
            if str_element in seen and str_element != ".":
                return False
            else:
                seen.add(str_element)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # starting from the rows:
        for i in range(9):
            if not self.isValidList(board[i]):
                return False
        
        # then the columns:
        for i in range(9):
            column_list = []
            for j in range(9):
                column_list.append(board[j][i])
            if not self.isValidList(column_list):
                return False

        # then the 3*3 subblocks
        for i in [0, 3, 6]:
            for j in [0, 3, 6]:
                subblock_list = []
                for k in range(3):
                    for l in range(3):
                        subblock_list.append(board[i+k][j+l])
                if not self.isValidList(subblock_list):
                    return False
        
        return True











        