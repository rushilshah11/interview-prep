class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        complements = {}
        rtn = {}

        for i in range(len(nums)):
            c = target - nums[i]

            if c in complements:
                return [complements[c], i]
            
            complements[nums[i]] = i
            
        
