class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = defaultdict(list)

        for u,v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visit = set()
        q = collections.deque([(0,-1)])
        visit.add(0)
        
        while q:
            node, parent = q.popleft()
            for nei in adj_list[node]:
                if nei == parent:
                    continue
                if nei in visit:
                    return False
                visit.add(nei)
                q.append((nei, node))
        return len(visit) == n

