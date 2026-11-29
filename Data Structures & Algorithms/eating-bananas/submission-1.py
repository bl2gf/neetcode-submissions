class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxPiles = max(piles)
        l = 1
        r = maxPiles
        res = r
        while l <= r:
            mid = l + (r - l) // 2
            time = 0
            for pile in piles:
                time += math.ceil(pile/mid)
            if time > h:
                # need to increase mid/k
                l = mid + 1
            else:
                res = mid
                r = mid - 1
        return res
