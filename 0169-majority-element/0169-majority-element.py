class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        mp = {}
        n = len(nums)
        for i in nums:
            mp[i] = mp.get(i,0)+1
            if mp[i] > n//2:
                return i
        return -1


