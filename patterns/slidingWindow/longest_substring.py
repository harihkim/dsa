def lengthOfLongestSubstring(s: str) -> int:
    if len(s) < 2:
        return len(s)
    left = 0
    seen: set[str] = set()
    max_length = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_length = max(max_length, right - left + 1)
    return max_length

print(lengthOfLongestSubstring("abcabcbb"))
            
        



    