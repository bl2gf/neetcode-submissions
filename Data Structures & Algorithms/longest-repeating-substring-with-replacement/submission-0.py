class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0
        freq = {}
        for r in range(len(s)):
            # while freq.get(s[l], 0) > 0:
            #     l += 1
            freq[s[r]] = freq.get(s[r], 0) + 1
            maxFreq = max(freq.values())
            numReplacements = (r-l) + 1 - maxFreq
            while numReplacements > k:
                freq[s[l]] -= 1
                l += 1
                maxFreq = max(freq.values())
                numReplacements = (r-l) + 1 - maxFreq
            res = max(res, r-l + 1)
        return max(res, r-l + 1)