class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        
        for i in range(len(nums)-1):
            s=0
            for j in range(i,len(nums)):
                s+=nums[j]
                if s%k==0 and j-i>0:return True
        return False