# https://leetcode.com/problems/container-with-most-water/

def max_area(heights: list[int]) -> int:
    #brute force
    max_area = 0
    for index1, value1 in enumerate(heights[:-1]):
        for index2, value2 in enumerate(heights[index1+1:]):
            area = min(value1, value2) * (index2 - index1 + index1 + 1) 
            # adding index1 bsc of enumerate starting from index1+1
            # print(index1, index2, value1, value2, area)
            if area > max_area:
                max_area = area
    return max_area

def max_area(heights: list[int]) -> int:
    #optimized using two pointers
    max_area = 0
    left = 0
    right = len(heights) - 1
    while left < right:
        area = min(heights[left], heights[right]) * (right-left)
        if area > max_area:
            max_area = area
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return max_area
    

height = [1,8,6,2,5,4,8,3,7]
print(max_area(height))
    
            