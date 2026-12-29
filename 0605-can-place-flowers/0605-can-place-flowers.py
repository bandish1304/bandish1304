class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
    # First we check if n is already zero, then we put true
        if n == 0:
            return True
    # we have to do the loop
        for i in range(len(flowerbed)):
            left = (i == 0) or (flowerbed[i -1] == 0)
            right = (i == len(flowerbed) - 1)  or flowerbed[i + 1] == 0

        # Now we check if everything is 0 then we place 1
            if left and right and flowerbed[i] == 0:
                flowerbed[i] = 1
                n -= 1
                if n == 0:
                    return True
        return False