class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c:set() for word in words for c in word}
        for idx in range(1,len(words)):
            prev_word = words[idx-1]
            cur_word = words[idx]
            min_len = min(len(prev_word), len(cur_word))
            if len(prev_word) > len(cur_word) and prev_word[:min_len] == cur_word[:min_len]:
                return ""
            for idx in range(min_len):
                if prev_word[idx]!=cur_word[idx]:
                    adj[prev_word[idx]].add(cur_word[idx])
                    break
        
        visited = {} #false visited and not in current_path, True visited in current_path, not present not visited
        res = []
        def dfs(c):
            if c in visited:
                return visited[c]
            
            visited[c] = True
            for nei in adj[c]:
                if dfs(nei):
                    return True
            visited[c] = False
            res.append(c)

        for c in adj:
            if dfs(c):
                return "" #detected a loop

        res.reverse()
        return "".join(res)




