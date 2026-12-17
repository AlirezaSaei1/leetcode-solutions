class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        pref = [2] * n
        pref[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                pref[i] = pref[i - 1] + 1

        suff = [2] * n
        suff[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = max(max(pref), 1 + suff[1], pref[n - 2] + 1)

        for i in range(1, n - 1):
            ans = max(ans, pref[i - 1] + 1, 1 + suff[i + 1])

            if (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                left = pref[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                right = suff[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                ans = max(ans, left + 1 + right)

        return ans
