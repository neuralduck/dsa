def twoSum(nums: list[int], target: int) -> list[int]:
    ref = {}
    for i, n in enumerate(nums):
        if (target-n) in ref:
            return [ref[target-n], i]
        else:
            ref[n] = i
