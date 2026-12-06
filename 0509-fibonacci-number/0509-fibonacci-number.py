class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        d={
            0:0,
            1:1
        }
        def se(x):
            if x in d:
                return d[x]
            else:
                d[x]=se(x-1)+se(x-2)

            return d[x]
        return se(n)

            