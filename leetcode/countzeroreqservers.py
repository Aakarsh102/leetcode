from collections import defaultdict
class Solution:
    def countServers(self, n: int, logs: list[list[int]], x: int, queries: list[int]) -> list[int]:
        logs.sort(key = lambda x: x[1])
        newqueries = sorted([(q, i) for i, q in enumerate(queries)])
        l = 0 
        r = 0
        d = defaultdict(int)
        res = [0] * len(queries)
        for query, i in newqueries:
            while r < len(logs) and logs[r][1] <= query:
                d[logs[r][0]] += 1
                r += 1

            while l < r and logs[l][1] < query - x: 
                d[logs[l][0]] -= 1
                if d[logs[l][0]] == 0:
                    del d[logs[l][0]]
                l += 1
            res[i] = (n - len(d))
        return res

                
            
        