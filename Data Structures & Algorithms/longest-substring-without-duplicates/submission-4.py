class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr_set = set()
        l, r = 0, 0
        res = 0
        while r < len(s):
            while s[r] in curr_set:
                curr_set.remove(s[l])
                l += 1
            if r - l + 1 > res:
                res = r - l + 1
            curr_set.add(s[r])
            r += 1
        return res