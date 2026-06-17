class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt = {}
        for i in strs:
            ks = sorted(i)
            key = "".join(ks)
            if key not in dt:
                dt[key] = []
            dt[key].append(i)
        return(list(dt.values()))
            
                