class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        ans=[]
        path=[]
        def backtrack(start,count):
            if count==k:
                if sum(path)==n:
                    ans.append(path[:])
                    return 
                return 

            for i in range(start,10):
                if sum(path)+i>n:
                    break
                path.append(i)
                backtrack(i+1,count+1)
                path.pop()
        backtrack(1,0)
        return ans

        
