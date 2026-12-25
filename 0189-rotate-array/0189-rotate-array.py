class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # first we do k mod operation to divide the pair of numbers
        k = k % len(nums)
        
        # first we reverse the entire array and then 
        # we reverse the first half and then second half
        l = 0
        r = len(nums) - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
        # now we flip first half
        l = 0
        r = k-1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
        # now we flip second half
        l = k
        r = len(nums) -1 
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
