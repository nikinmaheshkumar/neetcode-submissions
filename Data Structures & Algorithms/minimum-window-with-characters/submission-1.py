class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        resLen = float("inf")
        res = [-1, -1]
        if len(t) > len(s):
            return ""
        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1
        needCount = len(need)    
        windowFreq = {}
        have = 0
        for r in range(len(s)):
            incoming = s[r]
            windowFreq[incoming] = 1 + windowFreq.get(incoming,0)
            if incoming in need and windowFreq[incoming] == need[incoming]:
                have += 1 
            while have == needCount:
                outgoing = s[l]
                if resLen > (r - l + 1):
                    res = [l,r]
                    resLen = r - l + 1
                windowFreq[outgoing] -= 1
                if outgoing in need and windowFreq[outgoing] < need[outgoing]:
                    have -= 1
                l+=1
        if resLen == float("inf"):
            return ""
        else:
            return s[res[0]:res[1]+1]