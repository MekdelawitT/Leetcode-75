class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        l=0
        r=0
        max_c=0
        while r<len(nums):
            if k>0:
                if nums[r]==0:
                    k-=1
                r+=1
            elif k==0 and nums[r]==1:
                r+=1
            else:
                if r-l>max_c:
                    max_c=r-l
                if nums[l]==0:
                    k+=1
                l+=1
        if r-l>max_c:
            max_c=r-l
        return max_c


                
