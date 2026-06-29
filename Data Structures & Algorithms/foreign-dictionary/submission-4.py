class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        edges = {char:set() for word in words for char in word}

        for idx in range(1,len(words)):
            prev_word = words[idx-1]
            cur_word = words[idx]
            min_len = min(len(prev_word), len(cur_word))
            if len(prev_word)>len(cur_word) and prev_word[:min_len]==cur_word[:min_len]:
                return ""
            for char_idx in range(min_len):
                if prev_word[char_idx] != cur_word[char_idx]:
                    edges[prev_word[char_idx]].add(cur_word[char_idx])
                    break
        visited = {}
        result = []
        def dfs(char):
            if char in visited:
                return visited[char]
            
            visited[char] = True
            for outdegree in edges[char]:
                if dfs(outdegree):
                    return True
            visited[char] = False
            result.append(char)
        
        for char in edges:
            if dfs(char):
                return ""
        
        result.reverse()
        return "".join(result)

