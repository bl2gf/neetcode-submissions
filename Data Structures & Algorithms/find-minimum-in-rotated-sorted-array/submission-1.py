class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0] <= nums[-1]:
            return nums[0]
        l = 0
        r = len(nums)
        while l < r:
            mid = l + (r - l) // 2
            leftArray = nums[l:mid]
            rightArray = nums[mid:r]
            if leftArray[0] <= leftArray[-1] and rightArray[0] <= rightArray[-1]:
                numRotations = mid
                break
            if leftArray[0] > leftArray[-1]:
                r = mid
                # left side is not sorted
            elif rightArray[0] > rightArray[-1]:
                # right side is not sorted
                l = mid
        return nums[numRotations % len(nums)]