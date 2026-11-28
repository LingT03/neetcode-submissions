class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # base case 
        if len(s) != len(t):
            return False

        countS = {}
        countT = {}

        for i in range(len(s)): # s.len == t.len
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1
        
        return countS == countT