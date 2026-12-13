class Solution:
    def repeatedCharacter(self, s: str) -> str:
        chars = set()
        for char in s:
            if char in chars:
                return char
            else:
                chars.add(char)