class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visit = [False] * n
        adj = defaultdict(list)
        res = 0
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        q = collections.deque()
        def bfs(node):
            q.append(node)
            visit[node] = True
            while q:
                cur_node = q.popleft()
                for nei in adj[cur_node]:
                    if not visit[nei]:
                        visit[nei] = True
                        q.append(nei)
        
        for i in range(n):
            if not visit[i]:
                bfs(i)
                res+=1
        return res
        