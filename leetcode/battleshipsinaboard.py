class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        m = len(board)
        n = len(board[0])
        count = 0
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'X':
                    count += 1
                    if i > 0 and j > 0:
                        if board[i - 1][j] == 'X' or board[i][j - 1] == 'X':
                            count -= 1

                    elif i == 0 and j > 0:
                        if board[i][j - 1] == 'X':
                            count -= 1
                    elif j == 0 and i > 0:
                        if board[i - 1][j] == 'X':
                            count -= 1

        return count
                
        