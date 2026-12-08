class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sol=[]
        seen=set()
        for i in range(len(nums)-2):
            for j in range(i+1,len(nums)-1):
                if (nums[i],nums[j]) in seen : continue
                seen.add((nums[i],nums[j]))
                complement = -1*(nums[i] + nums[j])
                left = j+1
                right = len(nums) - 1
                while left <= right:
                    mid = (left+right)//2
                    if nums[mid] == complement:
                        sol.append((nums[i],nums[j],nums[mid]))
                        break
                    elif nums[mid] < complement:
                        left = mid + 1
                    else:
                        right = mid - 1
        return sol