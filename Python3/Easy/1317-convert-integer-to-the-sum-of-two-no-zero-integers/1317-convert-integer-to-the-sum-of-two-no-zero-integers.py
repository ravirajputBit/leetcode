class Solution:
    def getNoZeroIntegers(self, n: int) -> list[int]:
        for x in range(1, n):
            if '0' not in str(x) + str(n-x):
                return [x, n - x]