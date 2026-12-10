class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        map=dict()
        for i,num in enumerate(nums):
            map[num]=i
        
        for[num1,num2] in operations:
            if num1 in map:
                map[num2]=map[num1]
                del map[num1]
            nums[map[num2]]=num2
        # for key,val in map.items():
        #     nums[val]=key

        return nums