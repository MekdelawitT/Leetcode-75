class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        s1=set(nums1)
        s2=set(nums2)
        answer=[]
        l=[]
        for i in s1:
            if i not in s2:
                l.append(i)
        answer.append(l)
        l=[]
        for i in s2:
            if i not in s1:
                l.append(i)
        answer.append(l)
        return answer
            
