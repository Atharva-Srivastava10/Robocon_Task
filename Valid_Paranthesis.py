class Solution:
    def isValid(self, s: str) -> bool:
        l = []
        i=0
        while i<len(s):
            if s[i]=="(" or s[i]=="{" or s[i]=="[":
                l.append(s[i])
                i+=1
            
            elif len(l)!=0:
                if s[i]==")" and l[-1]=="(" :
                    l.pop(-1)
                    i+=1
                    
                elif s[i]=="}" and l[-1]=="{":
                    l.pop(-1)
                    i+=1
                    
                elif  s[i]=="]" and l[-1]=="[" :
                    l.pop(-1)
                    i+=1
                    
                else:
                    return False
            else:
                return False
        if len(l)!=0:
            return False
        return True
