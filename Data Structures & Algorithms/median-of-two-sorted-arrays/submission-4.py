class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n = len(nums1) + len(nums2)

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        l, r = 0, len(nums1) - 1
        
        while True:
            m1 = l + (r-l) // 2
            m2 = (n // 2) - m1 - 2

            l1 = float("-inf") if m1 < 0 else nums1[m1]
            r1 = float("inf") if m1 + 1 >= len(nums1) else nums1[m1 + 1]
            l2 = float("-inf") if m2 < 0 else nums2[m2]
            r2 = float("inf") if m2 + 1 >= len(nums2) else nums2[m2 + 1]

            if l1 <= r2 and l2 <= r1:
                if n % 2 == 0:
                    return (max(l1, l2) + min(r1, r2)) / 2
                else:
                    return min(r1, r2)
            elif l1 > r2:
                r = m1 - 1
            else:
                l = m1 + 1
        
        return 0