class Solution:
    def numRookCaptures(self, board: list[list[str]]) -> int:
        col=-1
        row=-1
        for i in range(0,len(board)):
            for j in range(0,len(board[i])):
              if board[i][j]=="R":
                col=i
                row=j
                break
            if col != -1:
              break
        count = 0
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        for x,y in directions:
           i = col + x
           j = row + y
           while i>=0 and i<len(board) and j>=0 and j<len(board[0]):
             if board[i][j] == "B":
                break
             if board[i][j] == "p":
                count += 1
                break
             i += x
             j += y
        return count 