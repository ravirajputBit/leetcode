class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        # s = {}
        # cnt = 0
        # for i in range(len(nums)):
        #     if nums[i] in s:
        #         cnt += 1
        #         s[nums[i]] = i
        #     s[nums[i]] = i
        # return cnt
        return len(nums) - len(set(nums))
