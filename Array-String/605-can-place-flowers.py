class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """

        for i in range(len(flowerbed)):
            if n==0:
                break
            if flowerbed[i]==0:
                if i!=0 and flowerbed[i-1]!=0:
                    continue
                if i<len(flowerbed)-1 and flowerbed[i+1]!=0:
                    continue
                n-=1
                flowerbed[i]=1
            

        if n==0:
            return True
        return False
        
