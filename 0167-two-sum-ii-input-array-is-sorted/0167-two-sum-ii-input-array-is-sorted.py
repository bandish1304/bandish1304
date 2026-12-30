class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
    # so first we define two pointers
        l = 0
        r = len(numbers) -1

        while l < r:
         # Then we create a total
            total = numbers[l] + numbers[r]
            if total < target:
                l +=1
            elif total > target:
                r = r-1
            else:
                return [l+1, r+1]
        return []