class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        freq = Counter(nums)
        return sum(k for k, v in freq.items() if v == 1)