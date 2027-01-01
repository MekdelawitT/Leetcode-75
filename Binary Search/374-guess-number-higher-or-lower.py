# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num):

class Solution(object):
    def guessNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        def gues(l,r):
            mid=(r+l)/2
            x=guess(mid)
            if x==0:
                return mid
            elif x==-1:
                return gues(l,mid-1)
            else:
                return gues(mid+1,r)
            
        return gues(1,n)        
