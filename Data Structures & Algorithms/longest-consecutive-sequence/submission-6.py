class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ns = set(nums)
        longest = 0
        for i in ns:
            if i - 1 not in ns:
                length = 1
                while i + length in ns:
                    length += 1
                longest = max(longest, length)
        return longest