class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) > (n - 1):
            return False

        graph = [[] for i in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        seen = set()

        def dfs(node, parent):
            if node in seen:
                return False

            seen.add(node)
            for child in graph[node]:
                if child == parent:
                    continue
                if not dfs(child, node):
                    return False
            return True
        
        return dfs(0, -1) and len(seen) == n

      