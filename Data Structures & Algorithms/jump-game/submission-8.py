class Solution:
    def canJump(self, nums: List[int]) -> bool:

        if len(nums) == 1:
            return True
        
        seen = {}
        def dfs(i):
            # print(f"i:{i}, nums:{nums[i]}")
            if i in seen:
                return seen[i]

            if i < len(nums)-1 and i+nums[i] >= len(nums)-1:
                seen[i] = True
                return True
            
            if i + nums[i] > len(nums) -1:
                seen[i] = False
                return False
            
            for j in range(1, nums[i]+1):
                # print(f"j:{j}")
                if dfs(i+j):
                    seen[i+j] = True
                    return True
            
            seen[i] = False
            return False
        
        return dfs(0)