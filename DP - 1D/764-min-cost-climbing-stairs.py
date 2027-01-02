class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        dic={0:cost[0],1:cost[1]}
        def dp(n,cost):
            if n in dic:
                return dic[n]
            x=min(dp(n-1,cost),dp(n-2,cost))
            if n==len(cost):
                return x
            dic[n]=x+cost[n]
            return dic[n]

        
        return dp(len(cost),cost)
