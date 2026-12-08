
class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)

        prefix = [0] * (n+1)
        suffix = [0] * (n+1)

        for i in range(n):
            prefix[i+1] = prefix[i] + nums[i]

        for i in range(n-1, -1, -1):
            suffix[i] = suffix[i+1] + nums[i]

        mini = float("inf")
        idx = -1

        for i in range(1, n+1):

            left = prefix[i] // i

            if i == n:
                right = 0
            else:
                right = suffix[i] // (n-i)

            avg = abs(left - right)

            if avg < mini:
                mini = avg
                idx = i-1

        return idx
