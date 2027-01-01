class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        l=1
        r=max(piles)

        while l<r:
            mid=(r+l)//2
            summ=0

            for i in range(len(piles)):
                summ+=(piles[i]+mid-1)//mid

            if summ<=h:
                r=mid
            else:
                l=mid+1

        return l
