def is_anagram(word_1, word_2):
    """check whether two words are anagrams of each other or not"""
    if len(word_1) != len(word_2):
        return False
    count = {}
    for w in word_1:
        count[w] = count.get(w, 0) + 1
    for w in word_2:
        if count.get(w, 0) == 0:
            return False
        count[w] -= 1
    return True

assert is_anagram("listen", "silent") is True
assert is_anagram("anagram", "nagaram") is True
assert is_anagram("rat", "car") is False
assert is_anagram("aab", "abb") is False
assert is_anagram("", "") is True
assert is_anagram("a", "") is False
print('ok')