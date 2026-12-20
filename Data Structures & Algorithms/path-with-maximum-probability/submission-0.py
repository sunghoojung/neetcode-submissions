class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        graph = defaultdict(list)
        for (a, b), prob in zip(edges, succProb):
            graph[a].append((b, prob))
            graph[b].append((a, prob))

        dp = [0] * n 
        dp[start_node] = 1
        for _ in range(n - 1):
            changed = False
            for (a, b), prob in zip(edges, succProb):
                # layer 1 check, set changed = True if it updates
                if dp[a] * prob > dp[b]:
                    dp[b] = dp[a] * prob
                    changed = True
                # layer 2 check, set changed = True if it updates
                if dp[b] * prob > dp[a]:
                    dp[a] = dp[b] * prob
                    changed = True
            if not changed:
                break

        return dp[end_node]