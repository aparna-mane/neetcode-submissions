class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "@" + s
        return res
            

    def decode(self, s: str) -> List[str]:
        ot = []
        i = 0
        while i < len(s):
            j = i 
            while s[j]!="@":
                j+=1
            len_word = int(s[i:j])
            ot.append(s[j+1:j+1+len_word])
            i = j+1+len_word
        return ot