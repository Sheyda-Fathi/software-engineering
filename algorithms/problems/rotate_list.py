def rotate_list(nums, k):
    """return a new list rotated k steps to the right """
    if not nums:
        return []
    k = k % len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]


assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
assert rotate_list([1, 2, 3], 4) == [3, 1, 2]
assert rotate_list([], 3) == []
assert rotate_list([1, 2], 0) == [1, 2]
print("ok")