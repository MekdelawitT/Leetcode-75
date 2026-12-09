class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        dic={}
        for i in arr:
            if i not in dic:
                dic[i]=0
            dic[i]+=1
        s=set(dic.values())
        return len(dic)==len(s)
