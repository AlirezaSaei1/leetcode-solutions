class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        freq = Counter(blocks[:k])
        maxB = max(0, k - freq['B'])

        for i in range(k, len(blocks)):
            if freq['B'] == k:
                return 0
            else:
                freq[blocks[i]] += 1
                freq[blocks[i - k]] -= 1

            maxB = min(maxB, k - freq['B'])

        return maxB