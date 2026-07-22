def longestValidParentheses(s: str) -> int:
    max_len = 0
    stack = [-1]  # base index for length calculation

    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        else:  # ch == ')'
            stack.pop()
            if not stack:
                stack.append(i)  # new base index
            else:
                max_len = max(max_len, i - stack[-1])

    return max_len


# Quick tests
if __name__ == "__main__":
    print(longestValidParentheses("(()"))     # 2
    print(longestValidParentheses(")()())"))  # 4
    print(longestValidParentheses(""))        # 0
