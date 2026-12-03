class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numsSet = set(nums)

        rtn = 0
        for i in numsSet:
            if i-1 not in numsSet:
                curr_sequence = 1
                while i + curr_sequence in numsSet:
                    curr_sequence += 1
                rtn = max(rtn, curr_sequence)
        
        return rtn


