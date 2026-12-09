class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        for ch in sub:
            allowed[ch].add(ch)

        sub_allowed = [allowed[ch] for ch in sub]
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j, valid_chars in enumerate(sub_allowed):
                if s[i + j] not in valid_chars:
                    break
            else:
                return True

        return False