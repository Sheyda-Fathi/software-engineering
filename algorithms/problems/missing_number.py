def missing_number(nums):
    """count how many times each word appears in sentence"""
    expected_sum = ( (len(nums) + 1) * (len(nums) + 2) ) // 2
    real_sum = sum(nums)
    return (expected_sum - real_sum)


assert missing_number([1, 2, 4, 5]) == 3
assert missing_number([1, 2, 3]) == 4
assert missing_number([2, 3, 4]) == 1
assert missing_number([1]) == 2
print('ok')