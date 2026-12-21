class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rotting = []
        fresh = 0
        directions=[(0, 1), (1,0), (0, -1), (-1, 0)]
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                val = grid[r][c]
                if val == 1:
                    fresh += 1
                elif val == 2:
                    rotting.append((r,c))
        

        q = deque()
        for val in rotting:
            q.append(val)
        res = 0
        while q and fresh > 0:
            for i in range(len(q)):
                r,c = q.popleft()
                for row,col in directions:
                    if r + row < 0 or r + row >= len(grid) or c + col < 0 or c + col >= len(grid[0]):
                        continue
                    
                    newR = r + row
                    newC = c + col
                    if grid[newR][newC] == 1:
                        grid[newR][newC] = 2
                        q.append((newR, newC))
                        fresh -= 1
            res += 1

        if fresh == 0:
            return res
        else:
            return -1
        
        
            
            