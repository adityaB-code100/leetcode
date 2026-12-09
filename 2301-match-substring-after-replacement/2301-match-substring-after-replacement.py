class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        n=len(s)
        m=len(sub)
        map=dict()

        for [num1,num2] in mappings:
            if num1 not in map:
                map[num1]=set()
            map[num1].add(num2)
        
        print(map)
        
        for i in range(0,n-m+1):
            temp=s[i:i+m]
            res=True
            
            for j in range(m):
                if(temp[j]==sub[j]):
                    continue
                elif(sub[j] in map and temp[j] in map[sub[j]] ):
                    continue
                else:
                    res=False
                    break
            if(res):
                print(temp,sub)
                return True
        
        return False