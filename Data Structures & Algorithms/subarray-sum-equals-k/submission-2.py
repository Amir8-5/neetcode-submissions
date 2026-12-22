class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        res = 0
        prefix = {0:1}
        cur = 0
        
        for num in nums:
            cur += num
            diff = cur - k

            res += prefix.get(diff, 0)
            prefix[cur] = 1 + prefix.get(cur, 0)
        
        return res