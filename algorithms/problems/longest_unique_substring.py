def longest_unique_substring(s):
    """return the length of the longest substring without repeating characters"""
    seen = set()
    left=best = 0
    for right in range(len(s)):
        while s[right] in seen :
            seen.remove(s[left])
            left+=1
        seen.add(s[right])
        best = max(best,right-left+1)
    return best 

assert longest_unique_substring("abcabcbb") == 3
assert longest_unique_substring("bbbbb") == 1
assert longest_unique_substring("pwwkew") == 3
assert longest_unique_substring("") == 0
assert longest_unique_substring("abcdef") == 6
print('ok')