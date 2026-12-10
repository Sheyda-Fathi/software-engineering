def most_frequent(nums):
    """ return the most frequent element in a list """
    if not nums:
        return None
    words = {}
    for w in nums:
        words[w] = words.get(w, 0) + 1
    return max(words, key=words.get)


assert most_frequent([1, 3, 1, 3, 2, 1]) == 1
assert most_frequent([1, 1, 2, 2]) in (1, 2)
assert most_frequent([5]) == 5
assert most_frequent([]) is None
assert most_frequent(["a", "b", "a"]) == "a"
print("ok")
