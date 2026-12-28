class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        s=set()
        self.ans=0
        def dfs(i): 
            s.add(i)
            for j in range(len(isConnected)):
                if j not in s:
                    if isConnected[i][j]==1:
                        dfs(j)


        for i in range(len(isConnected)):
            if i not in s:
                self.ans += 1
                dfs(i)
        
        return self.ans


             
