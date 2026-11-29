class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        s = sum(nums)
        h = s%k
        return h