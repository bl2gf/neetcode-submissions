class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        def helper(i, currCombination, ansCombination, currSum):
            if i >= len(nums) or currSum >= target:
                if currSum == target:
                    ansCombination.append(currCombination.copy())
                return
            
            currCombination.append(nums[i])
            currSum += nums[i]
            helper(i, currCombination, ansCombination, currSum)

            mostRecent = currCombination.pop()
            currSum -= mostRecent
            helper(i+1, currCombination, ansCombination, currSum)
        
        ansCombination = []

        helper(0, [], ansCombination, 0)
        return ansCombination