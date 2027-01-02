class Solution(object):
    def tribonacci(self, n):
        """
        :type n: int
        :rtype: int
        """
        dic={0:0, 1:1, 2:1}
        def dp(n):
            if n in dic:
                return dic[n]
            else:
                x=dp(n-1)+dp(n-2)+dp(n-3)
                dic[n]=x
                return x
        
        return dp(n)
