def intersection(nums_1, nums_2):
    """return the unique elements that appear in both lists """
    return list(set(nums_1) & set(nums_2))


assert set(intersection([1, 2, 3], [2, 3, 4])) == {2, 3}
assert set(intersection([1, 2, 2, 3], [2, 3, 4])) == {2, 3}
assert intersection([1, 2], [3, 4]) == []
assert intersection([], [1, 2]) == []
assert set(intersection([1, 1, 1], [1, 1])) == {1}
print('ok')