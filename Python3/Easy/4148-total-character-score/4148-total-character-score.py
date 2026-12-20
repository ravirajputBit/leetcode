class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        m = {}
        for ch in word:
            m[ch] = m.get(ch, 0) + 1
        ans = 0
        for i in range(len(chars)):
            if m.get(chars[i]):
                ans += min(m[chars[i]], limits[i])
        
        return ans