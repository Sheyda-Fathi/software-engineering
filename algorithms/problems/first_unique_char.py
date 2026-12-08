def first_unique_char(word):
    """return the first character in a string that appears only once"""
    counts = {}
    for w in word:
        counts[w]=counts.get(w,0)+1
    for w in word:
        if counts[w]==1:
            return w
    return None

assert first_unique_char("leetcode") == "l"
assert first_unique_char("loveleetcode") == "v"
assert first_unique_char("aabb") is None
assert first_unique_char("") is None
assert first_unique_char("abc") == "a"
print('ok')