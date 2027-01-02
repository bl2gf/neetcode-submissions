class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        print(candidates)
        def helper(i, curComb, ansCombs, candidates, curSum, target):
            if i >= len(candidates):
                return

            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                if curSum + candidates[j] > target:
                    return
                curComb.append(candidates[j])
                curSum += candidates[j]

                if curSum == target:
                    ansCombs.append(curComb.copy())
                else:
                    helper(j+1, curComb, ansCombs, candidates, curSum, target)

                            
                last = curComb.pop()
                curSum -= last

        ans = []
        helper(0, [], ans, candidates, 0, target)
        return ans