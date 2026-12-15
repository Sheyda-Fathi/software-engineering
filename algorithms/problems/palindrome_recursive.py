def is_palindrome(s):
    """check whether a string is a palindrome, recursively"""
    s = s.lower()
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


assert is_palindrome("level") is True
assert is_palindrome("Level") is True
assert is_palindrome("abca") is False
assert is_palindrome("") is True
assert is_palindrome("a") is True
print("ok")