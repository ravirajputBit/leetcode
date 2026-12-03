class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        sum = 0
        while numBottles >= numExchange:
            sum += numExchange
            numBottles -= numExchange
            numBottles += 1
        
        return sum + numBottles