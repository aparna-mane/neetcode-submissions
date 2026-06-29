class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        visit = [False for _ in range(n)]
        res = 0
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        # dfs
        def dfs(node):
            for nei in adj[node]:
                if not visit[nei]:
                    visit[nei] = True
                    dfs(nei)
        
        for node in range(n):
            if not visit[node]:
                dfs(node)
                res+=1
        return res

