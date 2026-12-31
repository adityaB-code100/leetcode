class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        map=dict()

        for u,v in edges:
            map[u]=map.get(u,0)+1
            map[v]=map.get(v,0)+1

        
        for key,val in map.items():
            if val==len(edges):
                return key 