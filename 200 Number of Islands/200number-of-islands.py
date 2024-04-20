class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def expand(x, y, grid):
            q = [[x, y]]
            while q:
                c = q.pop()
                grid[c[1]][c[0]] = "0"
                for p in [[c[0] + 1, c[1]], [c[0] - 1, c[1]], [c[0], c[1] + 1], [c[0], c[1] - 1]]:
                    if p[0] < 0 or p[1] < 0:
                        continue
                    try:
                        if grid[p[1]][p[0]] == "1":
                            q.append(p)
                    except IndexError:
                        pass
            return grid
        t = 0
        while True:
            r = False
            for y, row in enumerate(grid):
                if r:break
                for x, cell in enumerate(row):
                    if r:break
                    if cell == "1":
                        grid = expand(x, y, grid)
                        t+=1
                        r = True
            if not r:break
        return t
