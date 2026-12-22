class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d=dict()

        for num in s:
            d[num]=d.get(num,0)+1
        
        print(d)

        temp=list(d.values())
        print(temp)

        temp.sort(reverse=True)
        if k>=len(temp):
            return 0
        total=0
        for i in range(k):
            total+=temp[i]

        return len(s)-total
