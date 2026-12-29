class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # With no constraints, ascending order is optimal
        if not edges:
            return sum(p * s for p, s in enumerate(sorted(score), 1))

        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        nodes = [(1 << i, pre[i], score[i]) for i in range(n)]
        dp = {0: 0}

        # Each layer holds the valid sets of size pos - 1
        for pos in range(1, n + 1):
            nxt = {}
            for mask, val in dp.items():
                for bit, need, s in nodes:
                    if not mask & bit and mask & need == need:
                        new = mask | bit
                        cand = val + s * pos
                        if cand > nxt.get(new, -1):
                            nxt[new] = cand
            dp = nxt

        return dp[(1 << n) - 1]