class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        groups = [{i} for i in range(n)]
        banned = [set() for _ in range(n)]

        for x, y in restrictions:
            banned[x].add(y)
            banned[y].add(x)

        ans = []
        for u, v in requests:
            if not groups[v].isdisjoint(banned[u]):
                ans.append(False)
            elif v in groups[u]:
                ans.append(True)
            else:
                ans.append(True)
                if len(groups[u]) < len(groups[v]):
                    u, v = v, u

                groups[u].update(groups[v])
                banned[u].update(banned[v])

                for member in groups[v]:
                    groups[member] = groups[u]
                    banned[member] = banned[u]

        return ans