class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height)-1

        res = 0
        while l < r:
            currWater = (r-l)*min(height[l], height[r])
            res = max(res, currWater)

            if height[r] > height[l]:
                l += 1
            else:
                r -= 1
        
        return res