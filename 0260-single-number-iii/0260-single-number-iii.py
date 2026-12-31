class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        x = x1 = x2 = 0
        for n in nums: x ^= n

        #first right bit element
        y = x & (-x)
        
        for num in nums:
            if num & y:
                x1 ^= num
            else:
                x2 ^= num

        return [x1, x2]