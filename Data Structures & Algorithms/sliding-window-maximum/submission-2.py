class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxArr = []
        l = 0
        r = k
        while r <= len(nums):
            maxArr.append(max(nums[l:r]))
            if r - l > k - 1:
                l+=1
            r+=1
        return maxArr
        
            