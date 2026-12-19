class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(s)
        i=0
        res=""
        k=0
        while i!=n and k<len(words):
            res+=words[k]
            k+=1
            i=len(res)
        

        return res==s
             
        