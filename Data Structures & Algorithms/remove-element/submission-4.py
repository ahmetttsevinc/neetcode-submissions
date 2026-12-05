class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:



        k = len(nums)
        i = 0
        while i < k:
            if nums[i] == val:
                nums.pop(i)
                k -= 1
                nums.append(0)
                continue
            i += 1


        return k