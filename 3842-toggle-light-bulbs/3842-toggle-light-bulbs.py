class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res=list()

        arr=[0]*100
        for num in bulbs:
            if arr[num-1]==0:
                arr[num-1]=1
            else:
                arr[num-1]=0
        print(arr)
        for i in range(len(arr)):
            if arr[i]==1:
                res.append(i+1)

        return res
        