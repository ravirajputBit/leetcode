class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        cnt = 1
        ans = 0
        for i in range(1, len(nums)):
            if nums[i-1] == nums[i]: cnt += 1
            else:
                ans += cnt * (cnt+1) // 2
                cnt = 1
        
        ans += cnt * (cnt+1) // 2
        return ans