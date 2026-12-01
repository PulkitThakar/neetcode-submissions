class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set()

        delta = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        
        def dfs(i, j):
            visit.add((i, j))
            for dx, dy in delta:
                x, y = i + dx, j + dy

                if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and (x,y) not in visit and grid[x][y] == "1":
                    visit.add((x, y))
                    dfs(x, y)
            
            return
        
        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and (i, j) not in visit:
                    res += 1
                    dfs(i, j)
        
        return res