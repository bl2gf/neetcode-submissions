class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []
        hashm = {}
        for i in range(len(nums)):
            resultant = target - nums[i]
            if resultant in hashm: # we found both ints
                result.append(hashm[resultant])
                result.append(i)
            else: #if we havent found both
                hashm[nums[i]] = i
            

        return result