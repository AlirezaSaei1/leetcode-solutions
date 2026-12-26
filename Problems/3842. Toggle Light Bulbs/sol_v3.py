class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mask = 0
        for b in bulbs:
            mask ^= 1 << b

        ans = []
        while mask:
            lsb = mask & -mask
            ans.append(lsb.bit_length() - 1)
            mask ^= lsb
        return ans
