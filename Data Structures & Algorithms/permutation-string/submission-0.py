class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        perm = {}
        for ch in s1:
            perm[ch] = perm.get(ch,0) + 1
        l = 0
        r = len(s1)
        while r <= len(s2):
            subStrFreq = {}
            subStr = s2[l:r]
            for ch in subStr:
                subStrFreq[ch] = subStrFreq.get(ch,0) + 1
            if perm == subStrFreq:
                return True
            l+=1
            r+=1
        return False