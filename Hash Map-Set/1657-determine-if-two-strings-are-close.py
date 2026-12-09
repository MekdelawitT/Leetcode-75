class Solution(object):
    def closeStrings(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """
        dic1={}
        for i in word1:
            if i not in dic1:
                dic1[i]=0
            dic1[i]+=1
        dic2={}
        for i in word2:
            if i not in dic1:
                return False
            if i not in dic2:
                dic2[i]=0
            dic2[i]+=1
        
        
        if dic1==dic2:
            return True
        if sorted(dic1.values())==sorted(dic2.values()):
            return True
        return False
