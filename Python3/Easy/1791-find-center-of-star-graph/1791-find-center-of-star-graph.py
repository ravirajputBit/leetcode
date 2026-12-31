class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        mp = dict()
        for e in edges:
            mp[e[0]] = mp.get(e[0], 0) + 1
            mp[e[1]] = mp.get(e[1], 0) + 1

        for m, n in mp.items():
            if n == len(edges):
                return m
        return -1
