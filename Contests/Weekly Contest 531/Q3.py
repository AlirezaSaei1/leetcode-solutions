class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        parent = {}
        steps = 0
        
        for i in range(n // 2):
            a, b = nums[i], nums[~i]
            while a in parent:
                if parent[a] in parent:
                    parent[a] = parent[parent[a]]
                a = parent[a]

            while b in parent:
                if parent[b] in parent:
                    parent[b] = parent[parent[b]]
                b = parent[b]

            if a != b:
                parent[a] = b
                steps += 1
        return steps©leetcode