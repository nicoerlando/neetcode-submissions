class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visit = set()
        q = deque()
        fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                    visit.add((r,c))
                elif grid[r][c] == 1:
                    fresh += 1

        def rot(r, c):
            nonlocal fresh
            if (r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] != 1 or (r,c) in visit):
                return 

            q.append((r, c))
            visit.add((r,c))
            fresh -= 1

        minutes = 0
        while q and fresh > 0:
            for _ in range(len(q)):
                row, col = q.popleft()
                rot(row + 1, col)
                rot(row - 1, col)
                rot(row, col + 1)
                rot(row, col - 1)
            minutes += 1
        
        return minutes if fresh == 0 else -1

