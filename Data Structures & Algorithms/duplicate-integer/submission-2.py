class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        valid_set = set(nums)
        return len(valid_set) != len(nums)

        