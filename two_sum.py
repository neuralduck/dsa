class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ref = {}
        for i, n in enumerate(nums):
            if (target-n) in ref:
                return [ref[target-n], i]
            else:
                ref[n] = i
