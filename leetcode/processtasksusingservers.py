from collections import deque 
import heapq
class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        avail = [] # store, (weight, index)
        not_avail = [] # store (free time, weight, index)

        n = len(servers)
        for i in range(n):
            heapq.heappush(avail, (servers[i], i))
        dq = deque(tasks)
        t = len(tasks)
        cur = 0 #current head of queue 
        i = 0 #current time
        ans = [-1] * t
        while cur < t:
            if not avail:
                i = not_avail[0][0]
            while not_avail and not_avail[0][0] <= i:
                c = heapq.heappop(not_avail)
                heapq.heappush(avail, (c[1], c[2]))

            while avail and cur < i and cur < t:
                c = heapq.heappop(avail)
                ans[cur] = c[1]
                heapq.heappush(not_avail, (i + tasks[cur], c[0], c[1]))
                cur += 1
            i += 1
        return ans 

            

        
        