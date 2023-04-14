class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        numsl = len(nums)

        if target < nums[0]: return 0
        elif target in nums: return nums.index(target)
        elif target > nums[-1]: return numsl

        for n in nums:
            if n > target:
                return nums.index(n)