def three_sum(nums: list[int]) -> list[list[int]]:
    result: list[list[int]] = []

    nums = sorted(nums)
    if nums is None or len(nums)<3:
        return []
    for i1, value1 in enumerate(nums[:-2]):
        if i1 > 0 and nums[i1] == nums[i1 - 1]:
            continue
        tofind = -value1
        left = i1 + 1
        right = len(nums) - 1
        while(left < right):
            if nums[left] + nums[right] == tofind:
                result.append([value1, nums[left], nums[right]])
                left += 1
                right -= 1
                while(left < right and nums[left] == nums[left -1] ):
                    left += 1
                while(left < right and nums[right] == nums[right + 1]):
                    right -= 1
            elif tofind > nums[left] + nums[right]:
                left += 1  
            else:
                right -= 1
    return result

            
                 
        
    