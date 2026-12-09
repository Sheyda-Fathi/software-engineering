def has_duplicate(nums):
    """check whether a list contains any duplicate element"""
    count = set()
    for n in nums:
        if n in count:
            return True
        count.add(n)
    return False


assert has_duplicate([1, 2, 3, 1]) is True
assert has_duplicate([1, 2, 3, 4]) is False
assert has_duplicate([]) is False
assert has_duplicate([1, 1]) is True
assert has_duplicate([5]) is False
print('ok')