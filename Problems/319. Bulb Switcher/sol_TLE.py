class Solution:
    def bulbSwitch(self, n: int) -> int:
        lights = [True] * n

        for i in range(2, n + 1):
            mult = 1
            while (mult * i) - 1 < n:
                idx = (mult * i) - 1
                lights[idx] = not lights[idx]
                mult += 1
            
        return sum(lights)