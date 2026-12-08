class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) == 2: return [nums[1],nums[0]]
        result = [1] * len(nums)

        for i in range(1, len(nums)):
            result[i] = result[i-1] * nums[i-1]

        suffix = 1

        for i in range(len(nums)-2, -1, -1):
            suffix *= nums[i+1]
            result[i] = suffix * result[i]

        return result