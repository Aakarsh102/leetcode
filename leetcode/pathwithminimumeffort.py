import heapq
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        n = len(heights)
        cols = len(heights[0])
        if n == 1 and cols == 1:
            return 0
        visited = set()
        visited.add((0, 0))
        m = -1
        pq = []
        if cols > 1:
            heapq.heappush(pq, (abs(heights[0][1] - heights[0][0]), (0,0), (0,1)))
        if n > 1:
            heapq.heappush(pq, (abs(heights[1][0] - heights[0][0]), (0,0), (1,0)))
        dirs = ((0, 1), (1, 0), (-1, 0), (0, -1))
        while True:
            cur = heapq.heappop(pq)
            a = cur[1]
            b = cur[2]
        
            if b not in visited:
                m = max(m, cur[0])
                visited.add(b)
                for i in dirs:
                    na = b[0] + i[0]
                    nb = b[1] + i[1]
                    if 0 <= na < n and 0 <= nb < cols and (na, nb) not in visited:
                        heapq.heappush(pq, (abs(heights[na][nb] - heights[b[0]][b[1]]), b, (na, nb)))
            if (n - 1, cols - 1) in visited:
                return m
        return m
            

            




