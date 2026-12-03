class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        item_graph = {i: [] for i in range(n)}
        item_deg = [0] * n

        group_graph = {i: [] for i in range(group_id)}
        group_deg = [0] * group_id

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_deg[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_deg[group[i]] += 1

        def get_order(graph, deg):
            q = []
            for node in range(len(deg)):
                if deg[node] == 0:
                    q.append(node)

            order = []
            idx = 0
            while idx < len(q):
                curr = q[idx]
                idx += 1
                order.append(curr)

                for nxt in graph[curr]:
                    deg[nxt] -= 1
                    if deg[nxt] == 0:
                        q.append(nxt)

            if len(order) == len(deg):
                return order
            return []

        items_sorted = get_order(item_graph, item_deg)
        groups_sorted = get_order(group_graph, group_deg)

        if not items_sorted or not groups_sorted:
            return []

        grouped = {}
        for item in items_sorted:
            g = group[item]
            if g not in grouped:
                grouped[g] = []
            grouped[g].append(item)

        ans = []
        for g in groups_sorted:
            if g in grouped:
                for item in grouped[g]:
                    ans.append(item)

        return ans