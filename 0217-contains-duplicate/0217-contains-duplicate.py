class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        map=dict()
        for num in nums:
            if num not in map:
                map[num]=0
            map[num]+=1
            if map[num]>=2:
                return True
        
        return False