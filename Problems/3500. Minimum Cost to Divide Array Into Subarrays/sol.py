class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)

        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        hull = []
        head = 0
        dp_next = 0

        for l in range(n - 1, -1, -1):
            j = l + 1
            m = -pref_nums[j]
            b = pref_nums[j] * pref_cost[j] + dp_next

            while len(hull) - head >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]
                if (b2 - b) * (m2 - m1) >= (b1 - b2) * (m - m2):
                    hull.pop()
                else:
                    break
            hull.append((m, b))

            x = pref_cost[l]
            while len(hull) - head >= 2:
                m1, b1 = hull[head]
                m2, b2 = hull[head + 1]
                if m2 * x + b2 <= m1 * x + b1:
                    head += 1
                else:
                    break

            m_best, b_best = hull[head]
            dp_next = m_best * x + b_best + k * (total_cost - x)

        return dp_next
