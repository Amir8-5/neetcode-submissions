class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        longest = 0
        if len(s) == 1:
            return 1

        freq = {s[i]:0 for i in range(len(s))}
        cur = 0
        while l <= r and r < len(s):
            freq[s[r]] += 1
            while l <= r and freq[s[r]] > 1:
                freq[s[l]] -= 1
                l += 1
            cur = r-l + 1
            longest = max(longest, cur)
            r += 1
        
        return longest



