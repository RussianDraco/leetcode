class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        h = len(grid); w = len(grid[0])
        c = sum([sum(s) for s in grid]) * 4
        for row in range(h):
            for cell in range(w):
                if grid[row][cell] == 1:
                    if cell + 1 <= w - 1:
                        if grid[row][cell + 1] == 1:
                            print("1 ", row, cell)
                            c -= 2
                    if not row > 0: continue
                    if grid[row - 1][cell] == 1:
                        print("2 ", row, cell)
                        c -= 2
        return c
