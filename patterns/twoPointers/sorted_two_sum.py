def twosum2(nums: list[int], target: int) -> list[int]:
    if len(nums) <= 1:
        return [-1, -1]
    left = 0
    right = len(nums) - 1
    while(left < right):
        if nums[left] + nums[right] == target:
            return [left, right]
        if nums[left] + nums[right] < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]

    