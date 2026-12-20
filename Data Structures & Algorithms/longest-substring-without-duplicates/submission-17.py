class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if not(s):
            return 0
        
        l =  0
        res = 1

        curChars = set()
        for r in range(len(s)):
            # print(curChars)
            if s[r] not in curChars:
                curChars.add(s[r])
                res = max(res, len(curChars))
            else:
                while l < r and s[r] in curChars:
                    if s[l] in curChars:
                        curChars.remove(s[l])
                    l += 1
                curChars.add(s[r])
                res = max(res, r-l)
            r += 1
        
        return res