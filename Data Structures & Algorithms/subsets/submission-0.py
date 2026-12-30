class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        def helper(i, ansList, currSet):
            if i >= len(nums):
                ansList.append(currSet.copy())
                return
            currSet.append(nums[i])
            i+=1
            helper(i, ansList, currSet)
            currSet.pop()
            helper(i, ansList, currSet)
            return
        ansList, currSet = [], []
        i = 0
        helper(i, ansList, currSet)

        return ansList

