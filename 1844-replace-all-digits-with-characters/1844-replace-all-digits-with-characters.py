class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res=list(s)
        n=len(s)
        for i in range(1,n,+2):
            c=(ord(res[i-1])+int(res[i]))
            print(c)
            res[i]=chr(c)
        return "".join(res)
        