def hasDuplicate(nums: list[int]) -> bool:
    def helper(remaining, visited):
        if not remaining:
            return False
        head, *tail = remaining
        if head in visited:
            return True
        return helper(tail, visited | {head})
    return helper(nums, set())
