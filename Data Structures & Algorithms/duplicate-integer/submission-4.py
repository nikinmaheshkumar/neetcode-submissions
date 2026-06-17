class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        print(seen)
        for x in nums:
            if x in seen:
                return True
            else:
                seen.add(x)
        return False