class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # heapq - min heap
        # negate all values to act as max heap
        
        heap = [-x for x in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)

            if x == y:
                continue
            else:
                heapq.heappush(heap, -abs(x-y))

        if heap:
            return -1 * heap[0]
        
        return 0