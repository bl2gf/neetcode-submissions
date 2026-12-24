class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []

        for p in points:
            distance = math.sqrt((0 - p[0])**2 + (0 - p[1])**2)
            tup = (distance * -1, p)
            if len(maxHeap) >= k:
                heapq.heappushpop(maxHeap, tup)
            else:
                heapq.heappush(maxHeap, tup)
        ans = []
        for p in maxHeap:
            ans.append(p[1])

        return ans