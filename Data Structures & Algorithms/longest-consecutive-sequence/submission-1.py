class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        len_longest_conseq_subsequence = 0
        for n in nums:
            if (n-1) not in nums: # start of the sequence
                length = 0
                while (n + length) in nums:
                    length+=1
                len_longest_conseq_subsequence = max(len_longest_conseq_subsequence, length)
        return len_longest_conseq_subsequence

                