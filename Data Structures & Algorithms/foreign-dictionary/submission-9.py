class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        edges = {}
        indegree = {}
        for word in words: 
            for char in word:
                edges[char] = set()
                indegree[char] = 0
        for idx in range(1,len(words)):
            prev_word, len_prev_word = words[idx-1], len(words[idx-1])
            cur_word, len_cur_word = words[idx], len(words[idx])
            min_len = min(len_prev_word, len_cur_word)
            if len_prev_word>len_cur_word and prev_word[:min_len] == cur_word[:min_len]:
                return ""
            for char_idx in range(min_len):
                if prev_word[char_idx]!=cur_word[char_idx]:
                    if cur_word[char_idx] not in edges[prev_word[char_idx]]:
                        edges[prev_word[char_idx]].add(cur_word[char_idx])
                        indegree[cur_word[char_idx]]+=1
                    break

        result = []
        def bfs():
            q = deque([char for char in edges if indegree[char]==0])
            while q:
                cur_char = q.popleft()
                result.append(cur_char)
                for nei in edges[cur_char]:
                    indegree[nei]-=1
                    if indegree[nei]==0:
                        q.append(nei)
        bfs()
        return "".join(result) if len(result)==len(edges) else ""

