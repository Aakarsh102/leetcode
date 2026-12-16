# from sortedcontainers import SortedList
# class Solution:
#     def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
#         self.nums = nums
#         n = len(nums)
#         s = [(nums[i], i) for i in range(n)]
#         d = {}
#         for i in s:
#             d[i[0]] = i[1]
#         s = SortedList(s)
#         for i in operations:
#             obj = s.remove((i[0], d[i[0]]))
#             new_obj = (i[1], d[i[0]])
#             del d[i[0]]
#             d[i[1]] = new_obj[1]
#             s.add(new_obj)
#         f = [0] * n
#         for i in range(n):
#             f[s[i][1]] = s[i][0]
#         return f
    
# better solution 

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {num: i for i, num in enumerate(nums)}

        for x, y in operations:
            d[y] = d[x]
            del d[x]

        ans = [0] * len(nums)

        for num, idx in d.items():
            ans[idx] = num

        return ans