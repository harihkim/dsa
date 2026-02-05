from collections import Counter

def minWindow(s: str, t: str) -> str:
    if len(t) > len(s):
        return ""
    
    t_count = Counter(t)
    window = {}
    have, need = 0, len(t_count)  # Track unique chars fully matched
    
    left = 0
    min_len = float("inf")
    result = ""
    
    for right in range(len(s)):
        # Expand: add s[right] to window
        char = s[right]
        window[char] = window.get(char, 0) + 1
        
        # Check if this char is now fully matched
        if char in t_count and window[char] == t_count[char]:
            have += 1
        
        # Shrink while window is valid
        while have == need:
            # Update minimum
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = s[left:right + 1]
            
            # Remove s[left] from window
            window[s[left]] -= 1
            if s[left] in t_count and window[s[left]] < t_count[s[left]]:
                have -= 1
            left += 1
    
    return result


# Test cases
print(minWindow("ADOBECODEBANC", "ABC"))  # "BANC"
print(minWindow("a", "a"))                 # "a"
print(minWindow("a", "aa"))                # ""

