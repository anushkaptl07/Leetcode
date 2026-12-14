class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        nums1.sort()
        nums2.sort()
        for i in nums1:
            if i in nums2:
                return i
        return min(nums1[0]*10+nums2[0],nums2[0]*10+nums1[0])