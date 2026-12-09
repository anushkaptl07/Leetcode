class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        n=len(grid)
        m= len(grid[0])
        min_i = n
        max_i = 0
        min_j = m
        max_j = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    min_i = min(min_i,i)
                    max_i = max(max_i,i)
                    min_j = min(min_j,j)
                    max_j = max(max_j,j)
        return (max_i-min_i+1)*(max_j-min_j+1)