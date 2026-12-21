class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = {}

        for i in nums:
            c[i] = c.get(i, 0) + 1

        h = []
        for n, f in c.items():
            heapq.heappush(h, (f, n))
            if len(h) > k: heapq.heappop(h)
        
        return [n for f, n in h]
        