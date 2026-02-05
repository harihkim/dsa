def isValidPalindrome(s: str) -> bool:
    if len(s) <= 1:
        return True
    left = 0
    right = len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if str.lower(s[left]) != str.lower(s[right]):
            return False
        left += 1
        right -= 1
    return True
