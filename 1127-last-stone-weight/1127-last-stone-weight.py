import heapq as hq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        hq.heapify_max(stones)
        
        while len(stones) >= 2:
            y = hq.heappop_max(stones)
            x = hq.heappop_max(stones)
            if y != x: hq.heappush_max(stones, abs(y - x))
        
        if stones: return stones[0]
        else: return 0
