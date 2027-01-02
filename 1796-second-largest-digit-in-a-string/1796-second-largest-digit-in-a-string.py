class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        maxi=""
        smaxi=""

        for c in s:
            if "0"<=c<="9":
                if c>maxi:
                    smaxi=maxi
                    maxi=c
                elif c>smaxi and c!=maxi:
                    smaxi=c

        return int(smaxi) if smaxi!="" else -1
        