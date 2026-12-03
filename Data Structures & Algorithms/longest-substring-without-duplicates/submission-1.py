class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        i = 0
        j = 1
        char = {}
        char[s[i]] = 1
        res=1
        while j < len(s):
            if s[j] not in char or char[s[j]] == 0:
                char[s[j]] = 1
                j+=1
            else:
                char[s[i]] -= 1
                res = max(res, (j-i))
                i+=1
            
        return max(res, (j-i))

#bcbbabcabaa