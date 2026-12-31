class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        x = x1 = x2 = diff = 0
        for n in nums: x ^= n

        while (x >> diff) & 1 != 1:
            diff += 1

        for num in nums:
            if (num >> diff) & 1 == 1:
                x1 ^= num
            else:
                x2 ^= num

        return [x1, x2]