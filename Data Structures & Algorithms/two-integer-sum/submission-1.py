class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev = {} # keep track of prev num indices: num -> index

        for i, num in enumerate(nums): # iterate through all nums
            diff = target - num # calculate diff btwn target and num

            if diff in prev: # if diff in prev return pair of indices
                return [prev[diff], i]
            
            prev[num] = i # add num and i to prev
