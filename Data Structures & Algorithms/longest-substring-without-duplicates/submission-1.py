class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        long = 0
        l = 0
        sett = set()
        for r in range(len(s)):
            while s[r] in sett:
                sett.remove(s[l])
                l += 1
            sett.add(s[r])
            temp = r - l + 1
            long = max(temp,long)
        return long          