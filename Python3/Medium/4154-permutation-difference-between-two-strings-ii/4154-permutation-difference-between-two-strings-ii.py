class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        r1 = defaultdict(deque)
        for i, x in enumerate(s):
            r1[x].append(i)

        res = 0
        for i, x in enumerate(t):
            res += abs(i- r1[x].popleft())
        return res