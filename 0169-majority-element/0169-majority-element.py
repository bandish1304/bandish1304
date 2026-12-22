class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        # so first we set numbers to None(0)
        # and we will count then nd check if count is 0 
        # then we attach tht number to count
        numbers = None
        count = 0

        for num in nums:
            if count == 0:
                numbers = num
            if numbers == num:
                count += 1
            else: 
                count -= 1
        return numbers
            
            