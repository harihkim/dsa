# 🧠 My DSA Patterns Review

> Personal notes from pattern-based DSA prep  
> Started: Jan 24, 2026

---

## Pattern 1: Two Pointers ✅

### When to Use
- Sorted arrays, finding pairs/triplets
- Palindrome checking
- In-place array modifications
- Comparing from both ends

### Two Types

| Type | Pointers | Use Case |
|------|----------|----------|
| Opposite Ends | `left=0, right=n-1` | Sorted pair search, palindromes |
| Same Direction | `slow, fast` | Remove duplicates, partition |

### Key Insight
> Move pointer to **eliminate possibilities** — don't check every pair!

### Problems Solved

#### 1. Valid Palindrome 🟢
[LeetCode](https://leetcode.com/problems/valid-palindrome/) | [My Solution](file:///\\wsl.localhost\Ubuntu\home\hari\hari\learn\dsa\patterns\twoPointers\valid_palindrome.py)

**How my solution works:**
- Two pointers at opposite ends (`left=0`, `right=len-1`)
- Skip non-alphanumeric chars with `isalnum()`
- Compare lowercase versions
- Move inward until pointers meet

```
"A man, a plan..." → left skips spaces, right skips punctuation, compare 'a' == 'a' ✓
```

---

#### 2. Two Sum II (Sorted) 🟢
[LeetCode](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | [My Solution](file:///\\wsl.localhost\Ubuntu\home\hari\hari\learn\dsa\patterns\twoPointers\sorted_two_sum.py)

**How my solution works:**
- Pointers at `left=0`, `right=len-1`
- If `sum == target` → found!
- If `sum < target` → need bigger, move `left` right
- If `sum > target` → need smaller, move `right` left

**Why it works:** Sorted array means moving left increases sum, moving right decreases it.

---

#### 3. 3Sum 🟡
[LeetCode](https://leetcode.com/problems/3sum/) | [My Solution](file:///\\wsl.localhost\Ubuntu\home\hari\hari\learn\dsa\patterns\twoPointers\3sum.py)

**How my solution works:**
1. **Sort the array** — enables two pointers + duplicate handling
2. **Fix first number** with outer loop
3. **Two pointers** on remaining array to find pair = `-fixed`
4. **Skip duplicates** at 3 places:
   - Outer loop: `if nums[i] == nums[i-1]: continue`
   - Left pointer: skip same values after finding match
   - Right pointer: skip same values after finding match

**Critical:** Use `if/elif/else`, not `if/if/else`!

---

#### 4. Container With Most Water 🟡
[LeetCode](https://leetcode.com/problems/container-with-most-water/) | [My Solution](file:///\\wsl.localhost\Ubuntu\home\hari\hari\learn\dsa\patterns\twoPointers\container_with_most_water.py)

**How my solution works:**
- Start with widest container (`left=0`, `right=len-1`)
- Calculate area: `min(height[left], height[right]) × (right-left)`
- Move the **shorter** pointer inward

**Why move shorter?**
- Width always shrinks as we go
- Only hope for bigger area = taller height
- Moving taller pointer can't help (min stays same or shrinks)
- Moving shorter pointer might find something taller

### My Mistakes to Remember
1. **3Sum**: Used `if` instead of `elif` → caused double pointer moves
2. **Container**: Forgot `return` statement

---

## Pattern 2: Sliding Window ✅

### When to Use
- "Contiguous subarray/substring"
- "Maximum/minimum length"
- "At most K distinct"

### Two Types

| Type | Window Size | Template |
|------|-------------|----------|
| Fixed | Given `k` | Add new, remove old |
| Variable | Expand/shrink | Expand right, shrink left when invalid |

### Key Insight
> Window never backtracks → O(n), not O(n²)

### Template (Variable Window)
```python
left = 0
for right in range(len(arr)):
    # Expand: add arr[right]
    while invalid():
        # Shrink: remove arr[left]
        left += 1
    result = max(result, right - left + 1)
```

### Problems Solved

#### 1. Longest Substring Without Repeating Characters 🟡
[LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | [My Solution](file:///\\wsl.localhost\Ubuntu\home\hari\hari\learn\dsa\patterns\slidingWindow\longest_substring.py)

**How my solution works:**
- Use a `set` to track chars in current window
- Expand `right` pointer, add char to set
- If duplicate found, shrink from `left` until valid
- Track `max_length = right - left + 1`

**My bug:** Used `while left < right` → loop exits early when left catches up. Fix: just `while right < len(s)`

---

#### 2. Minimum Window Substring 🔴
[LeetCode](https://leetcode.com/problems/minimum-window-substring/) | [My Solution](file:///\\wsl.localhost\Ubuntu\home\hari\hari\learn\dsa\patterns\slidingWindow\min_window_substring.py)

**How my solution works:**
1. Use `have/need` counters for O(1) validity check
2. `need` = number of unique chars in `t`
3. `have` = how many unique chars are fully matched
4. **Expand** right, increment `have` when a char count matches
5. **Shrink** left in a `while` loop while `have == need`
6. Update minimum each time before shrinking

```python
# Key insight: track "fully matched" chars, not compare entire dicts
if char in t_count and window[char] == t_count[char]:
    have += 1
```

**My mistake:** Only shrank once per iteration. Fix: use `while have == need` to keep shrinking.

### My Mistakes to Remember
1. **Longest Substring**: `while left < right` exits early
2. **Min Window**: Must shrink in a `while` loop, not just once

---

## Patterns Remaining

| # | Pattern | Status |
|---|---------|--------|
| 3 | HashMap/HashSet | ⏳ |
| 4 | Binary Search | ⏳ |
| 5 | BFS | ⏳ |
| 6 | DFS & Backtracking | ⏳ |
| 7 | Dynamic Programming | ⏳ |
| 8 | Greedy | ⏳ |
| 9 | Monotonic Stack | ⏳ |
| 10 | Heap | ⏳ |

---

## Quick Reference: Pattern Recognition

| If you see... | Try this pattern |
|---------------|------------------|
| Sorted array + pairs | Two Pointers |
| Contiguous subarray | Sliding Window |
| Frequency/duplicates | HashMap |
| "Sorted" + O(log n) | Binary Search |
| Shortest path | BFS |
| All paths / tree traversal | DFS |
| "Minimum/maximum" + choices | DP |
| Local optimal = global | Greedy |
| Next greater/smaller | Monotonic Stack |
| Top K / streaming | Heap |
