class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicates = set() # make set for easy lookup

        for num in nums: # iterate through all nums
            if num in duplicates: # if num already in set then dupe, return true
                return True
            duplicates.add(num) # add num to set
        
        return False # no duplicates were found return false
        