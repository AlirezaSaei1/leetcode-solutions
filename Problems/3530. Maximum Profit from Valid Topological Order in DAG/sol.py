class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        prereq = [0] * n
        out = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u
            out[u] |= 1 << v

        groups = {}
        for i in range(n):
            key = (prereq[i], out[i])
            if key in groups:
                groups[key].append(i)
            else:
                groups[key] = [i]

        g_scores = []
        g_size = []
        rep_prereq = []
        node_to_group = [0] * n

        for g, ((pre, _), nodes) in enumerate(groups.items()):
            g_scores.append(sorted(score[i] for i in nodes))
            g_size.append(len(nodes))
            rep_prereq.append(pre)
            for i in nodes:
                node_to_group[i] = g

        m = len(g_size)
        g_prereq = [0] * m
        for g in range(m):
            pre = rep_prereq[g]
            mask = 0
            while pre:
                lsb = pre & -pre
                pre ^= lsb
                mask |= 1 << node_to_group[lsb.bit_length() - 1]
            g_prereq[g] = mask

        shifts = [0] * m
        masks = [0] * m
        step = [0] * m
        g_bit = [1 << g for g in range(m)]
        cur_shift = 0
        target = 0

        for g in range(m):
            w = g_size[g].bit_length()
            shifts[g] = cur_shift
            masks[g] = (1 << w) - 1
            step[g] = 1 << cur_shift
            target |= g_size[g] << cur_shift
            cur_shift += w

        dp = {0: 0}
        cnt = [0] * m

        for pos in range(1, n + 1):
            ndp = {}
            for state, cur in dp.items():
                done = 0
                for g in range(m):
                    c = (state >> shifts[g]) & masks[g]
                    cnt[g] = c
                    if c == g_size[g]:
                        done |= g_bit[g]

                for g in range(m):
                    c = cnt[g]
                    if c < g_size[g] and (done & g_prereq[g]) == g_prereq[g]:
                        nxt = state + step[g]
                        val = cur + g_scores[g][c] * pos
                        if nxt not in ndp or val > ndp[nxt]:
                            ndp[nxt] = val
            dp = ndp

        return dp[target]
