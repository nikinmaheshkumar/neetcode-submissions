class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        
        for i in range(len(nums)):
            l = i + 1
            r = len(nums)-1
            while l < r:
                current = nums[i] + nums[l] + nums[r]
                if current == 0:
                    temp = [nums[i],nums[l],nums[r]]
                    if temp not in res:
                        res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                elif current > 0:
                    r-=1
                elif current < 0:
                    l+=1
        return res