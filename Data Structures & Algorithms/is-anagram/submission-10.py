import numpy as np
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        count = np.zeros(26, dtype=int)
        for i in range(len(s)):
            count[ord(s[i])-ord('a')] += 1
            count[ord(t[i])-ord('a')] -= 1

        # for j in range(len(count)):
        for j in count:
            if j!=0:
                return False
        return True