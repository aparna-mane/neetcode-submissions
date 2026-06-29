class Solution:
    def isValid(self, s: str) -> bool:
        pair_parentheses = {"]":"[", ")":"(", "}":"{"}
        visited = []

        for char in s:
            if char in pair_parentheses and visited:
                    if pair_parentheses[char] == visited[-1]:
                        visited.pop()
                    else:
                        print(char, visited)
                        return False
            else:
                visited.append(char)
        return False if visited else True

        
            
        