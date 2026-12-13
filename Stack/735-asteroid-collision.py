class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        ans=[]
        i=0
        while i<len(asteroids):
            if ans and asteroids[i]<0:
                if ans[-1]<0:
                    ans.append(asteroids[i])
                elif ans[-1]==-asteroids[i]:
                    ans.pop()
                elif min(ans[-1],-asteroids[i])==ans[-1]:
                    ans.pop()
                    i-=1
            else:
                ans.append(asteroids[i])
            i+=1
        return ans


        
