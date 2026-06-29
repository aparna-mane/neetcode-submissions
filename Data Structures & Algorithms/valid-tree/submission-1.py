class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return True
        adj = defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        q = collections.deque([(0,-1)])
        visit = set()
        
        def dfs(cur_node, parent):
            if cur_node in visit:
                return False
            visit.add(cur_node)
            for nei in adj[cur_node]:
                if nei == parent:
                    continue
                if not dfs(nei, cur_node):
                    return False
            return True
        return dfs(0, -1) and len(visit)==n