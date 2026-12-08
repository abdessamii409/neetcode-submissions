class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sol = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i - 1] == nums[i]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                somme = nums[i] + nums[left] + nums[right]

                if somme == 0:
                    sol.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left - 1] == nums[left]:
                        left += 1

                    while right > left and nums[right + 1] == nums[right]:
                        right -= 1

                elif somme < 0:
                    left += 1
                else:
                    right -= 1

        return sol