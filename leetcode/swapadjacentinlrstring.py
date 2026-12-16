class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        n = len(start)
        i = 0
        j = 0
        while True:
            while i < n and start[i] == 'X':
                i += 1
            while j < n and result[j] == 'X':
                j += 1
            if i == n or j == n: 
                if j == n and i == n:
                    return True
                return False
            if start[i] == result[j]:
                if start[i] == 'L' and j > i:
                    return False
                if start[i] == 'R' and j < i:
                    return False
            else:
                return False
            i += 1
            j += 1
        return True 