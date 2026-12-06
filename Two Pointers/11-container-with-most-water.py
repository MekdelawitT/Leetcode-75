class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        max_amount=0
        l=0
        r=len(height)-1
        while l<r:
            x=min(height[l],height[r])
            if x*(r-l)>max_amount:
                max_amount=x*(r-l)
            if x==height[l]:
                l+=1
            else:
                r-=1
        return max_amount
