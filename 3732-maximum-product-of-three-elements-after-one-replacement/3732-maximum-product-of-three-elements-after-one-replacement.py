
class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        n = len(nums)

        max_val = 10**5

        return max(
            nums[n-1] * nums[n-2] * max_val,
            nums[0] * nums[1] * max_val,
            nums[0] * nums[n-1] * (-max_val),
            nums[n-1] * nums[n-2] * (-max_val)
        )
