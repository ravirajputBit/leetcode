class Solution:
    def appealSum(self, s: str) -> int:
        l = [-1] * 26
        n = len(s)
        ans = 0
        for i in range(n):
            c = ord(s[i]) - ord("a")
            ans += (i - l[c]) * (n - i)
            l[c] = i
        return ans