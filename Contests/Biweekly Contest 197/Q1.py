class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        child = numChildren // 8
        adult = (numAdults + numChildren) // 12
        return 5 * min(child, adult)©leetcode