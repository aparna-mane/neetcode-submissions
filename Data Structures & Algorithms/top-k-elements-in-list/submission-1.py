class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        op = []
        freq_map = {}
        for n in nums:
            freq_map[n] = 1 + freq_map.get(n,0)
        
        sorted_freq_map  = sorted(freq_map.items(), key = lambda x:x[1], reverse= True)
        
        for i in range(k):
            if sorted_freq_map[i]:
                op.append(sorted_freq_map[i][0]) 
            else:
                break
        return op


        