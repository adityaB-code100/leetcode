class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res=0
        n=len(nums)

        for i in range(n):
            small=nums[i]
            large=nums[i]
            for j in range(i+1,n):
                small=min(small,nums[j])
                large=max(large,nums[j])
                res+=(large-small)
        
        return res
        