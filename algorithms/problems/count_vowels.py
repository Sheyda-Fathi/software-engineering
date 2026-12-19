def count_vowels(s):
    """return how many vowels (a, e, i, o, u) are in s, ignoring case"""
    vowels = set("aeiou")
    return sum(1 for ch in s.lower() if ch in vowels)


assert count_vowels("Hello World") == 3
assert count_vowels("") == 0
assert count_vowels("rhythm") == 0
assert count_vowels("AEIOU") == 5
print("ok")