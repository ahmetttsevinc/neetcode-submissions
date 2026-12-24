class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:

        left, right = 0, len(nums)-1
        
        while left < right:

            if nums[left] %2 != 0 and nums[right] %2 != 1:
                temp = nums[left]
                nums[left] = nums[right]
                nums[right] = temp
                left += 1
                right -= 1

            elif nums[left] %2 != 0 and nums[right] %2 == 1:
                right -= 1
            
            elif nums[left] %2 == 0 and nums[right] %2 != 1:
                left += 1

            else:
                left += 1
                right -= 1
        return nums