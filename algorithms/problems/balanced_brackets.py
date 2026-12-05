def is_balanced(s):
    '''returns True if every brackets is closed in the right way'''
    pairs = {')':'(' , '{':'}' , '[':']' }
    stack = []
    for ch in s:
        if ch in "{([":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


assert is_balanced("()[]{}") is True
assert is_balanced("{[()]}") is True
assert is_balanced("(]") is False
assert is_balanced("((") is False
assert is_balanced("") is True
print("ok")