class Solution(object):
    def increasingTriplet(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        
        i=float("inf")
        j=float("inf")
        for k in nums:
            if k<i and k<j:
                i=k
            elif k>i and k<j:
                j=k
            elif k>i and k>j:
                return True
        return False
