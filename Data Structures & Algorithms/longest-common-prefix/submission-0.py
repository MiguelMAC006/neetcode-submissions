class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for i in range(len(strs[0])): # use len of first string
            for s in strs: # iterate through all strs
                # if out of bounds or indexes don't match up then return lcp
                if i == len(s) or s[i] != strs[0][i]: 
                    return s[:i]
        
        return strs[0] # whole first string is lcp