class Solution:
    def topKFrequent(self, nums: List[int], ke: int) -> List[int]:
        
        freq_map = {}
        freq_counter = [[] for i in range(len(nums) + 1)]
        print(freq_counter)
        for num in nums:
            freq_map[num] = 1 + freq_map.get(num, 0)
        
        
        for k, v in freq_map.items():
            freq_counter[v].append(k)
        res = []
        for i in range(len(freq_counter) - 1, 0, -1):
            for n in freq_counter[i]:
                res.append(n)
                if len(res) == ke:
                    return res

        