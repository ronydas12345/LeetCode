class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        BITS = 32
        res = 0
        
        for b in range(BITS):
            b_sum = 0
            for n in nums:
                if ((1 << b) & n) > 0:
                    b_sum += 1
            
            if b_sum % 3 == 1:
                res += (1 << b)
        
        if res >= 2**(BITS-1):
            res -= 2**BITS

        return res