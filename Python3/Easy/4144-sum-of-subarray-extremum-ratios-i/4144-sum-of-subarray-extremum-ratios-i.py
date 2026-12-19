class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        sum = 0
        for i in range(len(nums)):
            mx, mn = nums[i], nums[i]
            for j in range(i, len(nums)):
                if mx < nums[j]: mx = nums[j]
                if mn > nums[j]: mn = nums[j]
                sum += mx/mn

        return sum