class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        valid_Set = set(nums)
        return len(valid_Set) != len(nums)

        