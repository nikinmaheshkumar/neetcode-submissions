class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dc = {}
        ns = set(nums)
        for n in ns:
            dc[n] = nums.count(n)
        op = sorted(dc, key=dc.get, reverse=True)[:k]
        return op