class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0 # length of new array but also next position for a number we keep

        for num in nums:
            # set nums[k] to curr num if != val to move the nums we want to keep to the front
            if num != val: 
                nums[k] = num
                k += 1
        
        return k