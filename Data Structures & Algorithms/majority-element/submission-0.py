class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        x = len(nums)
        y = x //2
        return nums[y]
        