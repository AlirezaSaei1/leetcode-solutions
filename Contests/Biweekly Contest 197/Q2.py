class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split()
        results = []

        for token in tokens:
            message, key = token.split('#')
            key = int(key)

            for char in message:
                results.append(chr((ord(char) - ord('a') - key) % 26 + ord('a')))

            results.append(' ')

        return ''.join(results[:-1])©leetcode