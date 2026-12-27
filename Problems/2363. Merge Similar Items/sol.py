class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        items = defaultdict(int)

        for val, weight in items1:
            items[val] += weight
        
        for val, weight in items2:
            items[val] += weight
        
        return [[val, items[val]] for val in sorted(items)]