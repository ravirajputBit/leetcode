class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        m = {}
        r = 1
        srt = sorted(arr)
        for i in range(len(arr)):
            if i>0 and srt[i] > srt[i-1]: r += 1
            m[srt[i]] = r

        for i in range(len(arr)):
            arr[i] = m[arr[i]]

        return arr