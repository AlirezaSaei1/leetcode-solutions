class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        hamsters = list(hamsters)
        answer  = 0

        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and hamsters[i - 1] == 'F':
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'F'
                    answer += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'F'
                    answer += 1
                else:
                    return -1
        
        return answer
                