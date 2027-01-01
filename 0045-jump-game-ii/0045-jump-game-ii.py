class Solution:
    def jump(self, nums: list[int]) -> int:
    # so first we need couple of variables
        result = 0
        i = 0
        end = 0
        far = 0
        n = len(nums)

    # Now we do the loop and check how far we can go
        for i in range(n-1):
    # we set how far it can go
            far = max(far, i+nums[i]) 
    # then we check if i = end then send enf to far and increase result by one
            if i == end:
                result += 1
                end = far
        return result