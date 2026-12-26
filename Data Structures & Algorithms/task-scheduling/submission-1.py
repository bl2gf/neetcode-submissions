class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {}
        for t in tasks:
            if t not in counts.keys():
                counts[t] = 1
            else:
                counts[t] += 1
        heap = []
        for letter, c in counts.items():
            heap.append(c * -1)
        heapq.heapify(heap)
        queue = deque()
        time = 0
        while len(heap) > 0 or len(queue) > 0:
            if len(queue) > 0:
                if queue[0][1] == time:
                    readyTask = queue.popleft()
                    heapq.heappush(heap, readyTask[0])
            if len(heap) > 0:
                top = heapq.heappop(heap) * -1
                top -= 1
                if top > 0 :
                    queue.append((top * -1, time + n + 1))

            time += 1
        return time

        
# t=0
# heap = 2
# queue = [(1, 3)]

# t = 1
# heap = []
# queue = [(1,3), (1,4)]

# t = 2

# t = 3
# queue = [(1,4)]
# heap = 