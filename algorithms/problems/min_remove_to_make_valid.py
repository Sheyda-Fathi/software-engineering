def min_remove_to_make_valid(s):
    """remove the fewest parentheses so the string becomes balanced"""
    stack = []
    to_remove = set()
    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        elif ch == ")":
            if stack:
                stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(stack)
    return "".join(ch for i, ch in enumerate(s) if i not in to_remove)


assert min_remove_to_make_valid("lee(t(c)o)de)") == "lee(t(c)o)de"
assert min_remove_to_make_valid("a)b(c)d") == "ab(c)d"
assert min_remove_to_make_valid("))((") == ""
assert min_remove_to_make_valid("abc") == "abc"
assert min_remove_to_make_valid("(a(b(c)d)") in ("a(b(c)d)", "(ab(c)d)", "(a(bc)d)")
print("ok")