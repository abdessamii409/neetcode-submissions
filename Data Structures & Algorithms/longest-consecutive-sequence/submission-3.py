class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        if len(nums) == 1: return 1
        nums = list(set(nums))
        nums.sort()
        m=1
        i=0
        ms=[]
        while i < len(nums)-1:
            if nums[i+1] == nums[i] + 1:
                m+=1
                if i == len(nums)-2:
                    ms.append(m)
            else:
                ms.append(m)
                m=1
            i+=1
        return max(ms,default=1)