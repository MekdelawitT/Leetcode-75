class Solution(object):
    def maxOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        operation_num=0
        dic={}
        for i in nums:
            if i>k:
                continue
            if i not in dic:
                dic[i]=0
            dic[i]+=1
        for i in nums:
            if k-i in dic and dic[i]>0:
                dic[i]-=1
                if dic[k-i]>0:
                    operation_num+=1
                    dic[k-i]-=1
                
        return operation_num
