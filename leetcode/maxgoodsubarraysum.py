class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        d = {}
        n = len(nums)
        pre = 0
        ans = float('-inf')
        for i in nums:
            for t in (i + k, i - k):
                if t in d:
                    ans = max(ans, pre + i - d[t])
            d[i] = min(d.get(i, float('inf')), pre)
            pre += i
        return ans if ans != float('-inf') else 0                