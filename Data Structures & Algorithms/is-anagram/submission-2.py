from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): # if s and t diff lengths they can't be anagrams
            return False

        # two counters to get freq of each char
        mapS = Counter(s)
        mapT = Counter(t)
        
        # check 
        return mapS == mapT