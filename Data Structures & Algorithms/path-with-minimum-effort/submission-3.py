import heapq
from typing import List

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        heap = [(0, 0, 0)]  # (effort, row, col)
        visited = set()

        while heap:
            e, r, c = heapq.heappop(heap)

            if (r, c) in visited:
                continue
            visited.add((r, c))

            if r == len(heights) - 1 and c == len(heights[0]) - 1:
                return e

            if r > 0 and (r - 1, c) not in visited:  # up
                heapq.heappush(heap, (max(e, abs(heights[r][c] - heights[r - 1][c])), r - 1, c))

            if r < len(heights) - 1 and (r + 1, c) not in visited:  # down
                heapq.heappush(heap, (max(e, abs(heights[r][c] - heights[r + 1][c])), r + 1, c))

            if c > 0 and (r, c - 1) not in visited:  # left
                heapq.heappush(heap, (max(e, abs(heights[r][c] - heights[r][c - 1])), r, c - 1))

            if c < len(heights[0]) - 1 and (r, c + 1) not in visited:  # right
                heapq.heappush(heap, (max(e, abs(heights[r][c] - heights[r][c + 1])), r, c + 1))

        return 0