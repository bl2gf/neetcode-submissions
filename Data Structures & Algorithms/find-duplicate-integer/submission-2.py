class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = 0
        fast = 0
        while fast < len(nums):
            slow = nums[slow]
            nextFast = nums[fast]
            fast = nums[nextFast]
            if slow == fast:
                break
        print(slow, nums[slow])
        print(fast, nums[fast])
        slow2 = 0
        while slow2 != slow:
            slow = nums[slow]
            slow2 = nums[slow2]
        return slow
        