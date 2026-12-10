class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        t = dict()
        for x, y in reversed(operations): t[x] = t.get(y, y)
        for i, x in enumerate(nums): nums[i] = t.get(x, x)
        return nums