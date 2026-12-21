class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        #initialize heap / heapify in n time 
        self.heap = []
        self.k = k

        for num in nums:
            self.add(num)
        # heap is maximum of k size (make it log(k) for pop and push)
        # heap push n times and on each push, check if push would take it over k length, if so, pop first, then push - n iterations (n * ) log (k) push + log (k) pop = nlog(k)

    def add(self, val: int) -> int:
        if len(self.heap) + 1 > self.k:
            if val < self.heap[0]:
                return self.heap[0]
            heapq.heappop(self.heap)
        heapq.heappush(self.heap, val)
        return self.heap[0]

