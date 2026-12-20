class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        answer = 0

        for i in range(n):
            curr_max = nums[i]
            curr_min = nums[i]
            for j in range(i + 1, n):
                if nums[j] > curr_max:
                    curr_max = nums[j]
                if nums[j] < curr_min:
                    curr_min = nums[j]
                answer += curr_max - curr_min

        return answer