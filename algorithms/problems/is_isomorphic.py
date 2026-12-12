def is_isomorphic(s, t):
    """check whether two strings are isomorphic"""
    if len(s) != len(t):
        return False
    map_st = {}
    map_ts = {}
    for c1, c2 in zip(s, t):
        if c1 in map_st and map_st[c1] != c2:
            return False
        if c2 in map_ts and map_ts[c2] != c1:
            return False
        map_st[c1] = c2
        map_ts[c2] = c1
    return True


assert is_isomorphic("egg", "add") is True
assert is_isomorphic("foo", "bar") is False
assert is_isomorphic("paper", "title") is True
assert is_isomorphic("ab", "aa") is False
assert is_isomorphic("", "") is True
print("ok")