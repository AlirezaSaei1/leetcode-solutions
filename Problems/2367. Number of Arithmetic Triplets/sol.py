class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        ns = set(nums)
        count = 0

        for num in ns:
            if num + diff in ns and num + diff + diff in ns:
                count += 1
        
        return count
