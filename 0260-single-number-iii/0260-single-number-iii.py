class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        x = x1 = x2 = diff = 0
        for n in nums: x ^= n

        while (x >> diff) & 1 != 1:
            diff += 1

        #first right bit element
        y = x & (-x)
        print(y)

        for num in nums:
            if num & y:
                x1 ^= num
            else:
                x2 ^= num

        return [x1, x2]