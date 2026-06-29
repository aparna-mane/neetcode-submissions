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
        visit.add(0)
        while q:
            cur_node, parent = q.popleft()
            for nei in adj[cur_node]:
                if nei == parent:
                    continue
                if nei in visit:
                    return False
                visit.add(nei)
                q.append((nei, cur_node))

        return len(visit)==n