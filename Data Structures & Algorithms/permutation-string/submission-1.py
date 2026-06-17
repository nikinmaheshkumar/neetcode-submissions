class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        perm = {}
        window = {}
        for ch in s1:
            perm[ch] = perm.get(ch, 0) + 1
        for ch in s2[:len(s1)]:
            window[ch] = window.get(ch, 0) + 1
        if perm == window:
            return True
        l = 0
        for r in range(len(s1), len(s2)):
            outgoing = s2[l]
            incoming = s2[r]
            window[outgoing] -= 1
            if window[outgoing] == 0:
                del window[outgoing]
            window[incoming] = window.get(incoming, 0) + 1
            l += 1
            if perm == window:
                return True
        return False