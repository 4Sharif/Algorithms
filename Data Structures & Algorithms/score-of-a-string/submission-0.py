class Solution:
    def scoreOfString(self, s: str) -> int:
        res = []
    
        i = 0
        j = 1
        while j <= (len(s) - 1):
            diff = abs(ord(s[j]) - ord(s[i]))
            res.append(diff)
            i += 1
            j += 1
        
        return sum(res)