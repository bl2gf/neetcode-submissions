class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        for i in range(len(stones)):
            stones[i] = stones[i] * -1
        heapq.heapify(stones)
        while len(stones) > 1:
            yStone = heapq.heappop(stones) * -1
            xStone = heapq.heappop(stones) * -1
            if xStone != yStone:
                yStone = yStone - xStone
                heapq.heappush(stones, yStone * -1)
        
        if len(stones) > 0:
            return stones[0] * -1
        else:
            return 0