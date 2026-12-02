import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequency = {}
        for i in nums:
            frequency[i] = frequency.get(i, 0) + 1
        
        heap = []
        for num, freq in frequency.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return list(x[1] for x in heap)