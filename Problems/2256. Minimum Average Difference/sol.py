class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_sum = [0] * n
        prefix_sum[0] = nums[0]

        for i in range(1, n):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i]
        
        min_diff = float('inf')
        answer = 0
        
        for i in range(n):
            avg_diff_p1 = prefix_sum[i] // (i + 1)
            avg_diff_p2 = (prefix_sum[-1] - prefix_sum[i]) // (n - i - 1) if i < n - 1 else 0
            diff = abs(avg_diff_p1 - avg_diff_p2)

            if diff < min_diff:
                min_diff = diff
                answer = i
        
        return answer