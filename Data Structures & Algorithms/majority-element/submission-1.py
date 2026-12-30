class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort() # sort array O(nlogn)
        return nums[len(nums) // 2] # majority element will be at index n // 2