class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:

        left, right = 0, len(nums)-1
        
        while left < right:

            if nums[left] %2 != 0 and nums[right] %2 != 1: # if hey need to be swapped
                temp = nums[left]
                nums[left] = nums[right]
                nums[right] = temp
                left += 1
                right -= 1

            elif nums[left] %2 != 0 and nums[right] %2 == 1: # if right is is in the correct place and needs to proceed
                right -= 1
            
            elif nums[left] %2 == 0 and nums[right] %2 != 1: # if left is is in the correct place and needs to proceed
                left += 1

            else: # if they are both at the correct place and needs to proceed
                left += 1
                right -= 1
        return nums