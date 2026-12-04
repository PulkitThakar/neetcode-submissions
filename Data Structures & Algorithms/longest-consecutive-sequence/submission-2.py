class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)

        res = 0
        for i in nums_set:
            if i - 1 in nums_set:
                continue
            curr = i
            curr_res = 0
            while curr in nums_set:
                curr_res += 1
                curr += 1
            if res < curr_res:
                res = curr_res
        
        return res