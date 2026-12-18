class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i, plot in enumerate(flowerbed):
            if n == 0:
                return True

            left_clear = i == 0 or flowerbed[i - 1] == 0
            right_clear = i == len(flowerbed) - 1 or flowerbed[i + 1] == 0

            if plot == 0 and left_clear and right_clear:
                flowerbed[i] = 1
                n -= 1

        return n == 0