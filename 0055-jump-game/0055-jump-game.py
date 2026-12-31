class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
    # first we initialize the target that would be the last number
        target = n-1

    # Now we do the loop
        for i in range(n-1,-1,-1):
    # now we initialize the max jump
            max_jump = nums[i]
            if max_jump + i >= target:
                target = i
        return target == 0  # return target to 0 means false