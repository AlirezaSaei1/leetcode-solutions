class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])

        queue = deque()
        visited = set()

        for i in range(m):
            for j in range(n):
                value = grid[i][j]

                up = value % 2
                right = (value // 2) % 2
                down = (value // 4) % 2
                left = (value // 8) % 2

                if (i == 0 and up) or (j == n - 1 and right) or (i == m - 1  and down) or (j == 0 and left):
                    queue.append((i, j, 1))
                    visited.add((i, j))


        while queue:
            i, j, steps = queue.popleft()
            if i == target[0] and j == target[1]:
                return steps

            value = grid[i][j]

            up = value % 2
            right = (value // 2) % 2
            down = (value // 4) % 2
            left = (value // 8) % 2

            neighbors = []

            if up and i > 0:
                neighbors.append((i - 1, j))

            if right and j < n - 1:
                neighbors.append((i, j + 1))

            if down and i < m - 1:
                neighbors.append((i + 1, j))

            if left and j > 0:
                neighbors.append((i, j - 1))

            for x, y in neighbors:
                if (x, y) not in visited:
                    visited.add((x, y))
                    queue.append((x, y, steps + 1))

        return -1©leetcode