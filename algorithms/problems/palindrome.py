def is_palindrome(s):
    '''return True if the string reads the same both ways'''
    s = s.lower()
    left,right = 0 , len(s)-1
    while left < right:
        if s[left] != s[right]:
            return False
        left +=1
        right -=1
    return True


assert is_palindrome("level") is True
assert is_palindrome("Level") is True
assert is_palindrome("abca") is False
assert is_palindrome("") is True
print("ok")