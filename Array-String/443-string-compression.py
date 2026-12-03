class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        lenn=1
        start=0
        for i in range(len(chars)):
            if i<len(chars)-1 and chars[i]==chars[i+1]:
                lenn+=1
            else:
                chars[start]=chars[i]
                if lenn==1:
                    start=start+1
                elif lenn>9:
                    x=str(lenn)
                    for j in range(len(x)):
                        chars[start+1]=x[j]
                        start+=1
                    start+=1
                else: 
                    chars[start+1]=str(lenn)
                    start=start+2
                lenn=1
        
        return start
