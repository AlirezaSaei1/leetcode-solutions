class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        values = sorted(freq.values())

        return sum(values[:max(0, len(values) - k)])