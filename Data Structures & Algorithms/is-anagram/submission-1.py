class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sSet = set(s)
        tSet = set(t)
        sFreq = {}
        tFreq = {}

        for i in sSet:
            sFreq[i] = s.count(i)
        for j in tSet:
            tFreq[j] = t.count(j)
        if sFreq != tFreq:
            return False
        else:
            return True
        