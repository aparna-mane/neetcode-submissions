class Solution:
    def isValid(self, s: str) -> bool:
        para_pair  = {"}":"{", "]":"[", ")":"("}
        visited = []
        for char in s:
            if char in para_pair:
                if visited and para_pair[char]==visited[-1]:
                    visited.pop()
                else:
                    return False
            else:
                visited.append(char)   
        return False if visited else True

        
            
        