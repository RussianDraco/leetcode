class Solution(object):
    def twoSum(self, nums, target):
        n1 = 0
        for num in nums:
            n_left = target - num
            rest_nums = nums
            rest_nums[n1] = "."
            if n_left in rest_nums:
                n2 = 0
                for num in nums:
                    if n_left == num:
                        return [n1, n2]
                    n2+=1
            n1+=1