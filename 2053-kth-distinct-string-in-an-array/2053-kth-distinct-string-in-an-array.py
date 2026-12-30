class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        map=dict()

        for i,c in enumerate(arr):
            if c not in map:
                map[c]=i
            else:
                map[c]=-1
        
        for c in arr:
            if map[c]!=-1:
                if k==1:
                    return c
                else:
                    k-=1
                
        return ""
        
        