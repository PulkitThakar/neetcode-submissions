class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # top_k = [float("-inf") for i in range(k)]

        # for n in nums:
        #     if n > top_k[0]:
        #         i = 0
        #         while i < k - 1 and n > top_k[i + 1]:
        #             top_k[i] = top_k[i + 1]
        #             i += 1
        #         top_k[i] = n
        # return top_k[0]

        top_k = []

        for i in range(k):
            heapq.heappush(top_k, nums[i])
        
        for i in range(k, len(nums)):
            if top_k[0] < nums[i]:
                heapq.heappush(top_k, nums[i])
                heapq.heappop(top_k)
        
        return top_k[0]
