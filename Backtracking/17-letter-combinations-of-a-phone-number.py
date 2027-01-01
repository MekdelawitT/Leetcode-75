class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        ans=[]
        dic={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxzy"}
        self.path=""
        def backtrack(start):
            if len(self.path)==len(digits):
                ans.append(self.path)
                return 
            for i in dic[digits[start]]:
                self.path+=i
                backtrack(start+1)
                self.path=self.path[:-1]
        
        backtrack(0)
        return ans
