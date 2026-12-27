def remove_element(nums, val):
    """remove all occurrences of val from nums in place, keeping order"""
    write = 0
    for read in range(len(nums)):
        if nums[read] != val:
            nums[write] = nums[read]
            write += 1
    return write


nums = [3, 2, 2, 3]
k = remove_element(nums, 3)
assert k == 2 and nums[:k] == [2, 2]
nums = [0, 1, 2, 2, 3, 0, 4, 2]
k = remove_element(nums, 2)
assert k == 5 and nums[:k] == [0, 1, 3, 0, 4]
assert remove_element([1, 1], 1) == 0
assert remove_element([], 5) == 0
print("ok")