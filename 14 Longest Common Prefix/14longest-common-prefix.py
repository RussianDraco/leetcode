class Solution(object):
    def longestCommonPrefix(self, strs):
        pref = strs[0]
        curprefl = len(pref)
        for st in strs:
            while not st[:curprefl] == pref:
                pref = pref[:len(list(pref))-1]
                curprefl -= 1
        
        return pref
                
