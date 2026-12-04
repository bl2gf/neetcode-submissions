class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = 0
        char = {}
        for c in s1:
            char[c] = char.get(c, 0) + 1
        for r in range(len(s2)):
            print (s2[l], s2[r], l, r)
            if s2[r] not in char:
                while l <= r:
                    if s2[l] in char:
                        char[s2[l]] += 1
                    l+=1
            else:
                while char[s2[r]] == 0:
                    char[s2[l]] +=1
                    l+=1
                char[s2[r]] -= 1
                    
            if r-l + 1 == len(s1):
                print(r,l, char)
                return True
            print(char)
        return False