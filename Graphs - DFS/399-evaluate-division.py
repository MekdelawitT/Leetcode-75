class Solution(object):
    def calcEquation(self, equations, values, queries):
        """
        :type equations: List[List[str]]
        :type values: List[float]
        :type queries: List[List[str]]
        :rtype: List[float]
        """
        dic={}
        for i in range(len(equations)):
            if equations[i][0] not in dic:
                dic[equations[i][0]]=[]
            if equations[i][1] not in dic:
                dic[equations[i][1]]=[]
            dic[equations[i][0]].append([equations[i][1],values[i]])
            dic[equations[i][1]].append([equations[i][0],(1/values[i])])

        ans=[]
        
        def dfs(x,y,summ):
            if x==y:
                return summ
            s.add(x)
            for i in range(len(dic[x])):
                if dic[x][i][0] not in s:
                    result=dfs(dic[x][i][0],y,summ*dic[x][i][1])
                    if result!=-1:
                        return result
            return -1.0

        for i in range(len(queries)):
            if queries[i][0] not in dic or queries[i][1] not in dic:
                ans.append(float(-1))
            else:
                s=set()
                summ=dfs(queries[i][0],queries[i][1],1.0)
                ans.append(summ)

        return ans
