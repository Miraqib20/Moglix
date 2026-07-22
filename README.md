# Longest Valid Parentheses

## Problem

Given a string containing just the characters `'('` and `')'`, return the length of the longest valid (well-formed) parentheses substring.

## Examples

Input: s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()".

Input: s = ")()())"
Output: 4
Explanation: The longest valid parentheses substring is "()()".

Input: s = ""
Output: 0

## Constraints

- 0 <= s.length <= 3 * 10^4
- s[i] is '(' or ')'

## Approach

This solution uses a **stack of indices**.

1. Push `-1` onto the stack first, to act as a base marker for length calculations.
2. Iterate through the string:
   - If the character is `(`, push its index onto the stack.
   - If the character is `)`:
     - Pop the top of the stack.
     - If the stack is now empty, push the current index — it becomes the new "base" for future calculations (since this `)` has no match).
     - Otherwise, the substring between the current index and the new top of the stack is valid. Update `max_len` with `i - stack[-1]`.
3. Return `max_len`.

### Complexity

- **Time:** O(n) — single pass through the string.
- **Space:** O(n) — stack can hold up to n indices.

## Usage

```bash
python longest_valid_parentheses.py
```

## File Structure
