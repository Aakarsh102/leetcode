class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        if k == 1:
            return max(nums )
        left = 0
        right = 0
        d = {nums[0]:0}
        n = len(nums)
        if n < k:
            return 0
        s = 0
        m = 0
        pre = [nums[0]]
        while right < n - 1:
            pre.append(pre[-1] + nums[right + 1])
            c = nums[right + 1]

            if c in d:
                new_left = d[c] + 1
                for i in range(left, new_left):
                    del d[nums[i]]
                left = new_left
            d[c] = right + 1
            
            right += 1
            print(right, left)
            if right - left + 1 == k:
               # print(right, left)
                s = pre[-1] - (pre[left - 1] if left > 0 else 0)
                m = max(s, m)
                del d[nums[left]]
                left += 1
                # print(d.get(nums[left], -111111))
        return m
            

        