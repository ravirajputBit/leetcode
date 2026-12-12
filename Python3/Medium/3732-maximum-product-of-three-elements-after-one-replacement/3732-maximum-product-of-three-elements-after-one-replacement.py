class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        fst = 0
        snd = 0
        for num in nums:
            x = abs(num)
            if fst < x:
                snd = fst
                fst = x
            elif snd < x: snd = x

        return fst * snd * 10 ** 5