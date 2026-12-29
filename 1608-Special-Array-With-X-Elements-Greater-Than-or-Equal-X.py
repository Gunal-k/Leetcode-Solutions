class Solution:
    def specialArray(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        for i in range(n):
            count = n - i
            if (i == 0 or nums[i - 1] < count) and nums[i] >= count:
                return count
        return -1   
