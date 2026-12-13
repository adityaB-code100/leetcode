class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left=0
        for i,num in enumerate(nums):
            if nums[left]!=0:
                left+=1
            
            elif nums[left]==0 and num!=0:
                nums[left]=num
                nums[i]=0
                left+=1
            
        
        