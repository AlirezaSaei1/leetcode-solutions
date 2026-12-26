class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        lights = []

        for key in freq:
            if freq[key] % 2 != 0:
                lights.append(key)
        
        return sorted(lights)
