class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        l=""
        
        for i in range(len(s)):
            
            if s[i]=="]":
                l=""
                while stack and stack[-1]!="[":
                    l=stack.pop()+l
                stack.pop()
                x=""
                while stack and stack[-1].isdigit():
                    x=stack.pop()+x
                l=l*int(x)
                stack.append(l)
                
            else:
                stack.append(s[i])
        
        
        return "".join(stack)


            

               
