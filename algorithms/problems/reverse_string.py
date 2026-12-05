def reverse_string(s):
    ''' returns the string reversed'''
    return s[::-1]

assert reverse_string("abc") == "cba"
assert reverse_string("") == ""
assert reverse_string("a") == "a"
print("ok")