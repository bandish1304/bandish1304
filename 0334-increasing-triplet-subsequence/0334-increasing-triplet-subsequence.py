class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
    # so first we have create two variable
        num_i = float('inf')
        num_j = float('inf')
    # Then we do the loop
        for num in nums:
            if num <= num_i:
                num_i = num
            elif num <= num_j:
                num_j = num
            else:
                return True
        return False