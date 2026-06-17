from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dc = defaultdict(list)
        for s in strs:
            ss = "".join(sorted(s))
            dc[ss].append(s)   
        return list(dc.values())
        