class Solution:
    def countMaxOrSubsets(self, nums: list[int]) -> int:
        res = 0
        for i in nums: res = res | i
        
        def dfs(i, c_res):
            if i == len(nums): 
                if c_res == res: return 1
                else: return 0
            return dfs(i + 1, c_res) + dfs(i + 1, c_res | nums[i])
        
        return dfs(0, 0)