from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list) # tuple of letter counts -> list of strs

        for s in strs:
            key = [0] * 26 # counts of each letter as key
            for c in s: # calculate counts of each letter
                key[ord(c) - ord("a")] += 1
            
            # append s to result[key] but turn to tuple to hash
            result[tuple(key)].append(s) 
        
        # return values of result as a list of lists.
        return list(result.values())